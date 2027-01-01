"""Hygiène des secrets (Brique 5, étudiants 5.1 & 5.2).

Point d'entrée unique : masquer_secrets(texte) -> (texte_nettoye, nb_secrets).

Les détections vont du format le plus reconnaissable au plus général :
clés privées, URL de connexion, tokens, clés API, puis affectations.
Une valeur déjà masquée est ignorée ensuite : elle n'est donc comptée qu'une fois.

Limites : des regex ne trouvent pas tous les secrets. Échappent notamment à ce
module un secret sans contexte ni préfixe connu (« hunter2 » seul), un secret
encodé ou découpé, et un mot de passe non quoté qui contient des espaces.
"""

import re
from collections.abc import Callable

MASQUE = "[SECRET_MASQUE]"

# --- Formats reconnaissables sans contexte ----------------------------------

# Exemple : "-----BEGIN RSA PRIVATE KEY-----\nMIIEow...\n-----END RSA PRIVATE KEY-----"
#        -> tout le bloc devient [SECRET_MASQUE]
# Bloc PEM complet, ou tronqué (sans END) s'il est bien suivi de données base64.
_CLE_PRIVEE = re.compile(
    r"-----BEGIN (?P<type>[A-Z0-9 ]{0,30})PRIVATE KEY(?P<bloc> BLOCK)?-----"
    r"(?:(?:(?!-----BEGIN ).)*?-----END (?P=type)PRIVATE KEY(?: BLOCK)?-----"
    r"|(?=(?:\s|\\n)*[A-Za-z0-9+/=]{16}).*\Z)",
    re.DOTALL,
)

# Exemple : "postgres://admin:S3cret99@db.local:5432/app"
#        -> "postgres://admin:[SECRET_MASQUE]@db.local:5432/app"
# schema://utilisateur:MOT_DE_PASSE@hote -> seul le mot de passe est masqué.
_CONNEXION = re.compile(
    r"(?P<avant>\b[a-z][a-z0-9+.-]{1,20}://[^\s:/@\"'<>]{0,200}:)"
    r"(?P<valeur>[^\s/\"'<>]{1,200})(?=@)",
    re.IGNORECASE,
)

# Exemple : 'Authorization: Bearer abc123xyz'
#        -> 'Authorization: Bearer [SECRET_MASQUE]'
_AUTORISATION = re.compile(
    r"(?P<avant>\bAuthorization\\?[\"']?\s*[:=]\s*\\?[\"']?(?:Bearer|Basic|Token)\s+)"
    r"(?P<valeur>[\w.~+/=-]+)",
    re.IGNORECASE,
)
# Exemple : "Bearer tok3n_abc"        -> "Bearer [SECRET_MASQUE]"
#           "Bearer authentication"   -> inchangé (pas de chiffre, moins de 20 caractères)
# Sans en-tête, on exige un chiffre ou 20 caractères : « Bearer authentication » passe.
_BEARER = re.compile(
    r"(?P<avant>\bBearer\s+)(?P<valeur>(?=[\w.~+/=-]*\d|[\w.~+/=-]{20})[\w.~+/=-]{6,})",
    re.IGNORECASE,
)
# Exemple : "eyJhbGciOi.eyJzdWIiOi.SflKxwRJ"  (en-tête.contenu.signature)
#        -> "[SECRET_MASQUE]"
_JWT = re.compile(r"(?P<valeur>\beyJ[\w-]{5,}\.[\w-]{5,}\.[\w-]*)")

# Exemple : "sk-abcd1234efgh"        -> "[SECRET_MASQUE]"   (préfixe connu)
#           "AKIA" + 16 majuscules/chiffres (AWS), "ghp_..." (GitHub)
#           "sk-learn"               -> inchangé (aucun chiffre)
_CLE_API = re.compile(
    r"(?<![\w-])(?P<valeur>"
    r"sk-(?=[\w-]*\d)[\w-]{8,}"                  # OpenAI, Anthropic
    r"|[sr]k_(?:live|test)_[A-Za-z0-9]{10,}"     # Stripe
    r"|(?:AKIA|ASIA)[A-Z0-9]{16}"                # AWS
    r"|AIza[\w-]{30,}"                           # Google
    r"|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|glpat-[\w-]{15,}"
    r"|xox[abprs]-[A-Za-z0-9-]{10,}"             # Slack
    r"|(?:hf|npm|gsk)_[A-Za-z0-9]{20,}"          # Hugging Face, npm, Groq
    r")"
)

# --- Affectations : NOM_SENSIBLE = valeur ------------------------------------

# Exemple : password, db_password, api_key, mot de passe, mdp, token_prod
#           max_tokens, password_length -> non reconnus (le mot n'est pas à la fin)
# Le mot sensible doit TERMINER le nom : max_tokens et password_length passent.
_MOT_SENSIBLE = (
    r"(?:(?:api|access|secret|private|account|encryption|signing|auth|master)[ _-]?key"
    r"(?:[_-]id)?"
    r"|password|passwd|passphrase|pwd(?!\s*=\s*/)|(?<![a-z])pass"
    r"|mot[ _-]?de[ _-]?passe|mdp|cl[eé][ _-]?(?:api|secr[eè]te|priv[eé]e)"
    r"|secret|token|jeton|jwt|credentials?"
    r"|كلمة (?:السر|المرور)|(?:ال)?مودباس|(?:ال)?توكن)"
    r"(?:[_-](?:prod|dev|test|staging|\d{1,3}))?"
)
# Exemple : CLE_ILIACODE -> nom sensible ; CLE_PRIMAIRE -> ignoré
# CLE_ILIACODE est une clé, CLE_PRIMAIRE une notion de base de données.
_CLE_MAJUSCULE = r"(?-i:CLE_(?!PRIMAIRE|ETRANGERE|PUBLIQUE)[A-Z0-9_]{2,60})"
# STRIPE_KEY est un secret, PRIMARY_KEY une notion de base de données.
_KEY_MAJUSCULE = (
    r"(?-i:(?<!PRIMARY)(?<!FOREIGN)(?<!PUBLIC)(?<!UNIQUE)(?<!PARTITION)(?<!SORT)(?<!CACHE)_KEY)"
)

# Exemple : DB_PASSWORD, config.api_key, CLE_ILIACODE  (préfixe + mot sensible)
# Longueur bornée : évite un temps d'analyse explosif sur un très long mot.
_NOM = rf"(?<![\w.-])[\w.-]{{0,64}}?(?:{_MOT_SENSIBLE}|{_CLE_MAJUSCULE}|{_KEY_MAJUSCULE})"

# Exemple : "DB_PASSWORD=admin123" (fichier .env)
#        -> "DB_PASSWORD=[SECRET_MASQUE]"
# Variable d'environnement : majuscules, « = » collé, valeur jusqu'à l'espace.
_LIGNE_ENV = re.compile(
    rf"(?P<avant>(?:^|(?<=\s))(?=[A-Z0-9_]+=){_NOM}=)(?P<valeur>[^\s\"'=]\S*)",
    re.IGNORECASE | re.MULTILINE,
)
# Exemple : 'password = "admin123"'        -> 'password = "[SECRET_MASQUE]"'
#           '{"api_key": "abc123"}'         -> '{"api_key": "[SECRET_MASQUE]"}'  (JSON)
#           "token: abc123"                 -> "token: [SECRET_MASQUE]"           (YAML)
#           'pwd: str = "x9y8z7"'           -> 'pwd: str = "[SECRET_MASQUE]"'     (annotation)
_AFFECTATION = re.compile(
    rf"(?P<avant>(?P<nom>{_NOM})(?P<cle_quotee>\\?[\"'])?\]?"
    r"(?P<sep>[ \t]*:[ \t]*[A-Za-z_][\w.\[\]| ]{0,40}=(?!=)[ \t]*"  # nom: str = ...
    r"|[ \t]*(?:=>|:=|[!=]=|=|:)[ \t]*))"
    r"(?:"
    r"(?P<ouvre>[rbuf]{0,2}(?P<q>\"\"\"|'''|\"|'))"
    r"(?P<quotee>(?:\\.|(?!(?P=q))[^\\\n])+)"
    r"|(?P<ouvre_ech>\\[\"'])(?P<echappee>[^\"'\\\n]+)"             # JSON échappé
    r"|(?P<nue>[^\s\"'=&,;(){}\[\]\\][^\s\"'&,;)}\]]*)"
    r")",
    re.IGNORECASE,
)
# Exemple : "password dyal database howa admin123" -> "... howa [SECRET_MASQUE]"
#           "--password admin123"                  -> "--password [SECRET_MASQUE]"
#           "le mot de passe est oublié"           -> inchangé (pas de chiffre)
# « le mot de passe de la base est admin123 », « --password admin123 ».
# La valeur doit mêler lettres et chiffres, sinon toute phrase serait masquée.
_PHRASE = re.compile(
    rf"(?P<avant>(?:(?<![\w-])(?=--){_NOM}"
    rf"|{_NOM}(?:[ \t]+\w{{1,30}}){{0,4}}?[ \t]+(?:est|is|howa|hiya|هو|هي)[ \t]*:?)[ \t]+[\"'`]?)"
    r"(?P<valeur>(?=[^\s\"'`,;]*\d)(?=[^\s\"'`,;]*[A-Za-z])[^\s\"'`,;()=:]{6,}(?<![.?!]))",
    re.IGNORECASE,
)

# Exemple : None, null, "***", "...", "<token>", "${DB_PASS}", "$PASSWORD"
#        -> considérées comme non secrètes, donc jamais masquées
# Valeurs qui ne sont pas des secrets : vides, gabarits et références.
_NON_SECRET = re.compile(
    r"\s*(?:none|null|nil|true|false|undefined|bearer|basic|\*+|\.{3}|x{3,}"
    r"|<[^<>]*>|\[[A-Z_]+\]?|\$\w+|\$?\{.*\}?|%\(?\w*\)?s|//.*)?\s*",
    re.IGNORECASE,
)
# Exemple : "password: str" -> "str" est un type, pas une valeur
_TYPES = re.compile(
    r"(?:str|string|int|bytes|bool|any|object|number|optional\[?.*|secretstr)", re.IGNORECASE
)
# Exemple : "settings.password" -> nom de variable, pas un secret
_IDENTIFIANT = re.compile(r"[A-Za-z_][\w.]*")
# Exemple : "password = config.db_password" -> référence à une autre variable
_REFERENCE = re.compile(rf"(?:[A-Za-z_]\w*\.)*\w*{_MOT_SENSIBLE}", re.IGNORECASE)
# Exemple : "password = get_password()" -> appel de fonction, inchangé
_APPEL = re.compile(r"[A-Za-z_][\w.]*[(\[]")
# Exemple : la fin de 'token = abc  # commentaire\n' -> fin de ligne reconnue
_FIN_DE_LIGNE = re.compile(r"[ \t]*(?:#.*)?(?:\r?\n|\Z)")


def _est_non_secret(valeur: str) -> bool:
    """Vrai pour une valeur vide, un gabarit (${X}, <token>) ou déjà masquée."""
    return MASQUE in valeur or _NON_SECRET.fullmatch(valeur) is not None


def _remplacer(
    motif: re.Pattern[str], texte: str, ignorer: Callable[[re.Match[str]], bool]
) -> tuple[str, int]:
    """Masque le groupe « valeur » de chaque correspondance non ignorée, et compte."""
    nb = 0

    def substituer(m: re.Match[str]) -> str:
        nonlocal nb
        if ignorer(m):
            return m.group()
        nb += 1
        debut, fin = m.start("valeur") - m.start(), m.end("valeur") - m.start()
        return m.group()[:debut] + MASQUE + m.group()[fin:]

    return motif.sub(substituer, texte), nb


def _valeur_non_secrete(m: re.Match[str]) -> bool:
    return _est_non_secret(m["valeur"])


def _masquer_cles_privees(texte: str) -> tuple[str, int]:
    """Remplace tout le bloc PEM, en-têtes compris."""
    return _CLE_PRIVEE.subn(MASQUE, texte) #subn reurtn texte netoye et nb 


def _masquer_connexions(texte: str) -> tuple[str, int]:
    """Masque le mot de passe des URL de connexion, en gardant hôte et utilisateur."""
    return _remplacer(_CONNEXION, texte, _valeur_non_secrete)


def _masquer_tokens(texte: str) -> tuple[str, int]:
    """Masque les en-têtes Authorization, les Bearer isolés et les JWT."""
    total = 0
    for motif in (_AUTORISATION, _BEARER, _JWT):
        texte, nb = _remplacer(motif, texte, _valeur_non_secrete)
        total += nb
    return texte, total


def _masquer_cles_api(texte: str) -> tuple[str, int]:
    """Masque les clés reconnaissables à leur préfixe (sk-, AKIA, ghp_...)."""
    return _remplacer(_CLE_API, texte, _valeur_non_secrete)


def _env_non_secrete(m: re.Match[str]) -> bool:
    """Ignore API_KEY=os.getenv("X") et API_KEY=settings.API_KEY.""" 
    valeur = m["valeur"]
    reste = m.string[m.start("valeur"):].split("\n", 1)[0].rstrip().rstrip(",")
    est_appel = _APPEL.match(valeur) is not None and reste.endswith((")", "]")) 
    est_reference = "." in valeur and _REFERENCE.fullmatch(valeur.rstrip(",)")) is not None
    # login(user, password=saisie) : argument Python, traité ensuite par _AFFECTATION
    est_argument = m["avant"].islower() and re.fullmatch(r"[\w.-]+[,)\]}]+", valeur) is not None
    return _est_non_secret(valeur) or est_appel or est_reference or est_argument


def _nue_est_du_code(m: re.Match[str]) -> bool:
    valeur = m["nue"]
    sep = m["sep"] 
    suite = m.string[m.end():m.end() + 200]

    # Cas considérés comme du code\
    
    if _TYPES.fullmatch(valeur) or _APPEL.match(valeur):
        return True # on ne masque pas les types ni les appels de fonction

    if not any(c.isalnum() for c in valeur):
        return True 

    if valeur.isdigit() and len(valeur) < 4:
        return True

    if sep.strip() in ("==", "!="):
        return True

    # Une valeur dans une URL peut être un secret
    
    if m.start() > 0 and m.string[m.start() - 1] in "?&":
        return False

    # Vérifier les identifiants
    if _IDENTIFIANT.fullmatch(valeur):

        if _REFERENCE.fullmatch(valeur):
            return True

        contient_chiffre = any(c.isdigit() for c in valeur)

        if not contient_chiffre:
           # Clé entre guillemets : {"password": saisie}
            # ou "=" avec des espaces (style Python) : password = saisie
            # -> saisie est une variable, pas un secret : on ne masque pas. 
            if m["cle_quotee"] or (sep.strip() != ":" and sep != "="): 
                return True
            # Valeur suivie de , ) } ou ] : Client(token=jeton_recu)
            # -> argument de fonction, donc une variable : on ne masque pas.
            # } est possible dans un dictionnaire et surtout en js où cle n'est pas en accolade : {"token": jeton_recu}
            if suite[:1] in (",", ")", "}", "]"):  # Client(token=jeton_recu)
                return True

    # Après ":", une valeur sans chiffre est soit une phrase, soit une valeur YAML.
    # password: doit etre long  -> d'autres mots suivent : phrase, on ne masque pas (True)
    # password: azerty          -> fin de ligne : valeur YAML, on masque (False)
    if sep.strip() == ":" and not any(c.isdigit() for c in valeur):
        return _FIN_DE_LIGNE.match(suite) is None

    return False


def _masquer_affectations(texte: str) -> tuple[str, int]:
    texte, nb_env = _remplacer(_LIGNE_ENV, texte, _env_non_secrete)

    nb = 0

    def substituer(m: re.Match[str]) -> str:
        nonlocal nb

        # Récupérer la valeur
        valeur = m["nue"] if m["nue"] is not None else (
            m["quotee"] or m["echappee"]
        )

        # Ignorer les valeurs non secrètes
        if _est_non_secret(valeur):
            return m.group()

        # Ignorer le code dans les valeurs sans guillemets
        if m["nue"] is not None and _nue_est_du_code(m):
            return m.group()

        # Ignorer les comparaisons courtes
        if m["sep"].strip() in ("==", "!=") and len(valeur) < 6:
            return m.group()

        # Masquer la valeur
        nb += 1

        if m["nue"] is not None:
            return m["avant"] + MASQUE

        return m["avant"] + (m["ouvre"] or m["ouvre_ech"]) + MASQUE

    texte = _AFFECTATION.sub(substituer, texte)

    texte, nb_phrase = _remplacer(_PHRASE, texte, _valeur_non_secrete)

    return texte, nb_env + nb + nb_phrase


def masquer_secrets(texte: str) -> tuple[str, int]:
    """Remplace chaque secret détecté par [SECRET_MASQUE].

    Renvoie (texte nettoyé, nombre d'occurrences masquées). Un même secret présent
    deux fois compte pour deux. Lève TypeError si l'entrée n'est pas une chaîne,
    sans jamais recopier la valeur reçue dans le message.
    """
    if not isinstance(texte, str):
        raise TypeError(f"masquer_secrets attend une chaine, recu : {type(texte).__name__}")
    total = 0
    for etape in (
        _masquer_cles_privees,
        _masquer_connexions,
        _masquer_tokens,
        _masquer_cles_api,
        _masquer_affectations,
    ):
        texte, nb = etape(texte)
        total += nb
    return texte, total
