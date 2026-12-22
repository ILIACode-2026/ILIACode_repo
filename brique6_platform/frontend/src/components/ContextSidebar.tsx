import { useState } from "react";
import { ChevronDown, FolderClosed, FolderOpen, Sparkles, X } from "lucide-react";
import { motion } from "framer-motion";
import { collections, history, type Topic } from "../data";

type Selection = { select: (topic: Topic) => void };

function ModelSelector() {
  return (
    <section>
      <h2><label htmlFor="model">Ai Module</label></h2>
      <div className="model relative flex items-center">
        <Sparkles className="absolute left-3 pointer-events-none" size={18} fill="currentColor" />
        <select id="model" className="w-full h-full cursor-pointer appearance-none pl-9 rounded-lg">
          <option>Thinker</option>
          <option>Creative</option>
          <option>Fast</option>
        </select>
        <ChevronDown className="absolute right-2.5 pointer-events-none" size={20} />
      </div>
    </section>
  );
}

function ConversationHistory({ select }: Selection) {
  const [favorite, setFavorite] = useState(false);
  return (
    <section>
      <h2 tabIndex={-1} id="history">Conversations</h2>
      <div role="group" aria-label="Filter conversations" className="segments flex">
        {["Recent", "Favorite"].map((name, i) => {
          const active = favorite === Boolean(i);
          return <button key={name} aria-pressed={active} onClick={() => setFavorite(Boolean(i))}
            className="relative flex-1 rounded-full">
            {active && <motion.span className="pill absolute inset-0 rounded-full" layoutId="filter" transition={{ duration: 0.2 }} />}
            <span className="relative">{name}</span>
          </button>;
        })}
      </div>
      <ul className="topics">
        {history.slice(0, 4).filter(item => !favorite || item.favorite).map(item =>
          <li key={item.title}><button className="truncate" onClick={() => select(item)}>{item.title}</button></li>
        )}
      </ul>
    </section>
  );
}

function Collections({ select }: Selection) {
  const [expanded, setExpanded] = useState<string[]>(["Personal Assistant"]);
  return (
    <section>
      <h2 tabIndex={-1} id="collections" className="flex items-center gap-3">Collections <span className="badge">New</span></h2>
      {collections.map(({ name, items }) => {
        const active = expanded.includes(name);
        return <div className="collection" key={name}>
          <button className="folder flex w-full items-center gap-3" aria-expanded={active}
            onClick={() => setExpanded(active ? expanded.filter(n => n !== name) : [...expanded, name])}>
            {active ? <FolderOpen size={22} color="#378cf5" fill="#378cf5" strokeWidth={1.5} /> : <FolderClosed size={21} strokeWidth={1.7} />}
            {name}
            <ChevronDown size={19} className="ml-auto" />
          </button>
          <div className="disclosure" inert={!active} aria-hidden={!active}>
            <ul className="topics overflow-hidden list-disc">
              {items.map(item => <li key={item.title}>
                <button className="truncate" onClick={() => select(item)}>{item.title}</button>
              </li>)}
            </ul>
          </div>
        </div>;
      })}
    </section>
  );
}

export function ContextSidebar({ open, select, close }: Selection & { open: boolean; close: () => void }) {
  return (
    <aside id="context" aria-label="Chat options" inert={!open} aria-hidden={!open}>
      <div className="sidebar-content">
        <button className="dismiss" aria-label="Close options" onClick={close}><X size={20} /></button>
        <ModelSelector />
        <ConversationHistory select={select} />
        <Collections select={select} />
      </div>
    </aside>
  );
}
