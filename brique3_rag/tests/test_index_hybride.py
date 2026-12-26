import hashlib
import json
import sys
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock

import pytest

from brique3_rag.index_hybride import HybridSearchIndex, Qwen3Embedder
from brique3_rag.eval_recall import tokenize


POLICY = {
    "docs/": ["admin", "dev", "testeur", "stagiaire"],
    "deploiement/": ["admin"],
}
METADATA_FIELDS = {
    "chunk_id",
    "document_id",
    "source",
    "content_type",
    "section",
    "start_line",
    "end_line",
    "allowed_roles",
}


class StubEmbedder:
    model_id = "test-embedder"

    def encode(self, texts):
        vectors = []
        for text in texts:
            lower = text.casefold()
            vectors.append([
                float("sla" in lower or "p1" in lower),
                float("refund" in lower or "invoice" in lower),
            ])
        return vectors


def make_chunk(chunk_id, source, text, roles, start=1, end=4):
    return {
        "text": text,
        "chunk_id": chunk_id,
        "document_id": f"doc-{source}",
        "source": source,
        "content_type": "section",
        "section": chunk_id,
        "start_line": start,
        "end_line": end,
        "allowed_roles": roles,
    }


def create_files(tmp_path, chunks):
    acl_path = tmp_path / "acl_policy.json"
    acl_path.write_text(json.dumps(POLICY), encoding="utf-8")
    chunks_path = tmp_path / "chunks.jsonl"
    chunks_path.write_text(
        "".join(json.dumps(chunk) + "\n" for chunk in chunks),
        encoding="utf-8",
    )
    return chunks_path, acl_path


def make_index(tmp_path, acl_path):
    return HybridSearchIndex(
        tmp_path / "index",
        acl_path,
        embedder=StubEmbedder(),
        candidate_k=10,
    )


def test_build_indexes_chunks_with_coherent_metadata(tmp_path):
    chunks = [
        make_chunk(
            "public-1",
            "docs/help.md",
            "P1 SLA response window is two hours",
            ["admin", "dev", "stagiaire", "testeur"],
        ),
        make_chunk(
            "private-1",
            "deploiement/prod.md",
            "Private production deployment details",
            ["admin"],
        ),
    ]
    chunks_path, acl_path = create_files(tmp_path, chunks)
    index = make_index(tmp_path, acl_path)

    manifest = index.build(chunks_path)

    assert manifest["model_id"] == StubEmbedder.model_id
    assert set(manifest["roles"]) == {"admin", "dev", "testeur", "stagiaire"}
    assert set(index._role_data["stagiaire"]["chunks"][0]) == METADATA_FIELDS | {"text"}
    assert [chunk["chunk_id"] for chunk in index._role_data["stagiaire"]["chunks"]] == ["public-1"]


def test_build_reuses_valid_index_without_reencoding(tmp_path):
    chunks = [
        make_chunk(
            "public",
            "docs/help.md",
            "Public FAQ answer",
            ["admin", "dev", "stagiaire", "testeur"],
        )
    ]
    chunks_path, acl_path = create_files(tmp_path, chunks)
    original = make_index(tmp_path, acl_path)
    original.build(chunks_path)

    class NoReencodeEmbedder:
        model_id = StubEmbedder.model_id

        def encode(self, texts):
            raise AssertionError("valid persisted embeddings should be reused")

    reloaded = HybridSearchIndex(
        tmp_path / "index",
        acl_path,
        embedder=NoReencodeEmbedder(),
        candidate_k=10,
    )

    assert reloaded.build(chunks_path)["generation"] == original._manifest["generation"]


def test_qwen_embedder_uses_cuda_for_model_loading_and_encoding(monkeypatch):
    model_module = ModuleType("sentence_transformers")
    calls = {}

    class FakeModel:
        device = "cuda:0"

        def encode(self, texts, **kwargs):
            calls["encode_device"] = kwargs["device"]
            return SimpleNamespace(tolist=lambda: [[0.25, 0.75]])

    def create_model(model_id, **kwargs):
        calls["load_device"] = kwargs["device"]
        return FakeModel()

    model_module.SentenceTransformer = create_model
    torch_module = ModuleType("torch")
    torch_module.cuda = SimpleNamespace(
        is_available=lambda: True,
        get_device_name=lambda index: "Test NVIDIA GPU",
    )
    monkeypatch.setitem(sys.modules, "torch", torch_module)
    monkeypatch.setitem(sys.modules, "sentence_transformers", model_module)

    embedder = Qwen3Embedder()
    assert embedder.encode(["sample"]) == [[0.25, 0.75]]
    assert embedder.device == "cuda:0"
    assert embedder.device_name == "Test NVIDIA GPU"
    assert calls == {"load_device": "cuda", "encode_device": "cuda:0"}


def test_hybrid_search_fuses_vector_and_bm25_rankings(tmp_path):
    chunks = [
        make_chunk(
            "sla",
            "docs/sla.md",
            "P1 SLA response window is two hours",
            ["admin", "dev", "stagiaire", "testeur"],
        ),
        make_chunk(
            "refund",
            "docs/refund.md",
            "Refund invoice processing",
            ["admin", "dev", "stagiaire", "testeur"],
        ),
    ]
    chunks_path, acl_path = create_files(tmp_path, chunks)
    index = make_index(tmp_path, acl_path)
    index.build(chunks_path)

    results = index.search("P1 SLA response time", "dev", top_k=2)

    assert results[0].chunk["chunk_id"] == "sla"
    assert results[0].rrf_score > 0
    assert results[0].vector_rank == 1
    assert results[0].bm25_rank == 1
    cached_bm25 = index._bm25_indexes["dev"]

    index.search("refund invoice", "dev", top_k=2)

    assert index._bm25_indexes["dev"] is cached_bm25


def test_persisted_index_reloads_and_searches(tmp_path):
    chunks = [
        make_chunk(
            "sla",
            "docs/sla.md",
            "P1 SLA response window is two hours",
            ["admin", "dev", "stagiaire", "testeur"],
        )
    ]
    chunks_path, acl_path = create_files(tmp_path, chunks)
    original = make_index(tmp_path, acl_path)
    original.build(chunks_path)

    loaded = make_index(tmp_path, acl_path)
    loaded.load()

    assert loaded.search("P1 SLA", "stagiaire")[0].chunk["chunk_id"] == "sla"


def test_persistent_chroma_client_is_reused_and_closed(tmp_path, monkeypatch):
    chunks = [
        make_chunk(
            "public",
            "docs/help.md",
            "Public FAQ answer",
            ["admin", "dev", "stagiaire", "testeur"],
        )
    ]
    chunks_path, acl_path = create_files(tmp_path, chunks)
    index = make_index(tmp_path, acl_path)
    index.build(chunks_path)

    client = index._client()
    close = Mock(wraps=client.close)
    monkeypatch.setattr(client, "close", close)

    assert index._client() is client
    index.close()

    close.assert_called_once_with()
    assert index._chroma_client is None
    assert index._client() is not client
    index.close()


def test_acl_is_enforced_and_chunk_acl_mismatch_is_rejected(tmp_path):
    chunks = [
        make_chunk(
            "public",
            "docs/help.md",
            "Public FAQ answer",
            ["admin", "dev", "stagiaire", "testeur"],
        ),
        make_chunk(
            "private",
            "deploiement/prod.md",
            "Private server password material",
            ["admin"],
        ),
    ]
    chunks_path, acl_path = create_files(tmp_path, chunks)
    index = make_index(tmp_path, acl_path)
    index.build(chunks_path)

    assert all(
        result.chunk["source"] == "docs/help.md"
        for result in index.search("server password", "stagiaire", top_k=5)
    )
    assert len(index._role_data["stagiaire"]["chunks"]) == 1
    with pytest.raises(ValueError, match="unknown or unauthorized role"):
        index.search("server password", "unknown", top_k=5)

    invalid = [
        make_chunk(
            "leaky",
            "deploiement/prod.md",
            "Secret",
            ["admin", "stagiaire"],
        )
    ]
    bad_chunks_path, _ = create_files(tmp_path, invalid)
    with pytest.raises(ValueError, match="ACL metadata does not match"):
        index.build(bad_chunks_path)


def test_acl_policy_change_invalidates_loaded_index(tmp_path):
    chunks = [
        make_chunk(
            "public",
            "docs/help.md",
            "Public FAQ answer",
            ["admin", "dev", "stagiaire", "testeur"],
        )
    ]
    chunks_path, acl_path = create_files(tmp_path, chunks)
    index = make_index(tmp_path, acl_path)
    index.build(chunks_path)
    changed_policy = {
        "docs/": ["admin", "dev", "testeur"],
        "deploiement/": ["admin"],
    }
    acl_path.write_text(json.dumps(changed_policy), encoding="utf-8")

    with pytest.raises(RuntimeError, match="ACL policy changed"):
        index.search("public FAQ", "stagiaire")


def test_index_rejects_duplicate_acl_prefixes_after_normalization(tmp_path):
    acl_path = tmp_path / "acl_policy.json"
    acl_path.write_text(
        json.dumps({
            "docs/": ["admin", "dev", "testeur", "stagiaire"],
            "docs": ["admin", "dev", "testeur", "stagiaire"],
        }),
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="Préfixe ACL dupliqué"):
        HybridSearchIndex(tmp_path / "index", acl_path, embedder=StubEmbedder())


def test_load_rejects_bm25_chunks_whose_acl_exceeds_source_policy(tmp_path):
    public = make_chunk(
        "public",
        "docs/help.md",
        "Public FAQ answer",
        ["admin", "dev", "stagiaire", "testeur"],
    )
    private = make_chunk(
        "private",
        "deploiement/prod.md",
        "Private production details",
        ["admin"],
    )
    chunks_path, acl_path = create_files(tmp_path, [public, private])
    original = make_index(tmp_path, acl_path)
    manifest = original.build(chunks_path)

    role_file = tmp_path / "index" / manifest["bm25_files"]["stagiaire"]["path"]
    role_payload = json.loads(role_file.read_text(encoding="utf-8"))
    private["allowed_roles"] = ["admin", "stagiaire"]
    role_payload["chunks"].append(private)
    role_payload["tokens"].append(tokenize(private["text"]))
    role_file.write_text(json.dumps(role_payload), encoding="utf-8")

    manifest_path = tmp_path / "index" / "index_manifest.json"
    manifest["bm25_files"]["stagiaire"]["sha256"] = hashlib.sha256(
        role_file.read_bytes()
    ).hexdigest()
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    loaded = make_index(tmp_path, acl_path)

    with pytest.raises(ValueError, match="ACL metadata does not match"):
        loaded.load()


def test_eval_recall_adapter_uses_hybrid_index_without_mutating_evaluator(tmp_path):
    chunks = [
        make_chunk(
            "sla",
            "docs/sla.md",
            "P1 SLA response window is two hours",
            ["admin", "dev", "stagiaire", "testeur"],
            10,
            15,
        )
    ]
    chunks_path, acl_path = create_files(tmp_path, chunks)
    index = make_index(tmp_path, acl_path)
    index.build(chunks_path)
    gold = {
        "pairs": [{
            "id": "GOLD-1",
            "question": "What is P1 SLA response?",
            "relevant_passages": [{
                "source": "docs/sla.md",
                "start_line": 10,
                "end_line": 15,
            }],
        }]
    }

    report = index.evaluate_gold(gold, chunks, roles=["admin"])

    assert report["by_role"]["admin"]["summary"]["recall@1"] == 1.0
