"use client";

import { useEffect, useRef, useState } from "react";
import { MotionConfig } from "framer-motion";
import { FolderClosed, Plus, Settings, Smile } from "lucide-react";
import { bedroom, type Message, type Topic } from "../data";
import { ChatWorkspace } from "./ChatWorkspace";
import { ContextSidebar } from "./ContextSidebar";

function UserProfile() {
  return <div className="avatar mt-auto" role="img" aria-label="Guest profile" />;
}

type Panel = "history" | "collections" | "model";

function NavigationSidebar({ start, reveal, home }: {
  start: () => void;
  reveal: (panel: Panel) => void;
  home: () => void;
}) {
  return (
    <nav aria-label="Main" className="rail flex flex-col items-center">
      <button className="new" aria-label="New chat" onClick={start}><Plus size={26} strokeWidth={1.5} /></button>
      <button aria-label="Conversations" onClick={() => reveal("history")}>
        <span className="grid grid-cols-2 gap-0.5">{[0,1,2,3].map(i => <span key={i} className="size-[9px] rounded-full bg-current" />)}</span>
      </button>
      <button aria-label="Collections" onClick={() => reveal("collections")}><FolderClosed size={22} stroke="#dddee2" strokeWidth={1.3} fill="currentColor" /></button>
      <button aria-label="Return to Aero example" onClick={home}><Smile size={23} className="face" stroke="#dddee2" strokeWidth={1.6} /></button>
      <button aria-label="Model settings" onClick={() => reveal("model")}><Settings size={21} fill="currentColor" strokeWidth={1.6} className="gear" /></button>
      <UserProfile />
    </nav>
  );
}

export function AppShell() {
  const [open, setOpen] = useState(true);
  const [compact, setCompact] = useState(false);
  const [messages, setMessages] = useState<Message[]>(bedroom);
  const [session, setSession] = useState(0);
  const toggleRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    const compact = matchMedia("(max-width: 1050px)");
    const resize = () => {
      setCompact(compact.matches);
      setOpen(!compact.matches);
    };
    resize();
    compact.addEventListener("change", resize);
    return () => compact.removeEventListener("change", resize);
  }, []);

  function reveal(panel: Panel) {
    setOpen(true);
    requestAnimationFrame(() => document.getElementById(panel)?.focus());
  }

  function load(next: Message[]) {
    setMessages(next);
    setSession(id => id + 1);
    if (matchMedia("(max-width: 1050px)").matches) setOpen(false);
    requestAnimationFrame(() => document.getElementById("prompt")?.focus());
  }

  function select(topic: Topic) {
    load([{ role: "user", text: topic.title }, { role: "assistant", text: topic.reply }]);
  }

  function close() {
    setOpen(false);
    requestAnimationFrame(() => toggleRef.current?.focus());
  }

  return (
    <MotionConfig reducedMotion="user">
      <div className="shell flex" data-open={open} onKeyDown={e => {
        if (e.key === "Escape" && open) close();
      }}>
        <div className="contents" inert={compact && open}>
          <NavigationSidebar start={() => load([])} home={() => load(bedroom)} reveal={reveal} />
          <ChatWorkspace key={session} messages={messages} open={open} toggleRef={toggleRef}
            toggle={() => open ? close() : reveal("model")}
            send={text => setMessages(previous => [...previous, { role: "user", text }])} />
        </div>
        {open && <button tabIndex={-1} className="scrim" aria-label="Dismiss sidebar" onClick={close} />}
        <ContextSidebar open={open} select={select} close={close} />
      </div>
    </MotionConfig>
  );
}
