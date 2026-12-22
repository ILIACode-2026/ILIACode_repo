import { useEffect, useRef, useState, type Ref } from "react";
import { ArrowUp, Check, ChevronRight, Copy, Paperclip, ThumbsDown, ThumbsUp, X } from "lucide-react";
import { motion } from "framer-motion";
import type { Message } from "../data";
import { ImageCarousel } from "./ImageCarousel";

function AeroMark({ size }: { size: number }) {
  return <svg width={size} height={size} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
    <circle cx="12" cy="12" r="2.5" />
    {[0,60,120,180,240,300].map(angle =>
      <circle key={angle} cx="21" cy="12" r="2.3" transform={`rotate(${angle} 12 12)`} />
    )}
  </svg>;
}

type Controls = { open: boolean; toggle: () => void; toggleRef: Ref<HTMLButtonElement> };

function ChatHeader({ open, toggle, toggleRef }: Controls) {
  return <header className="relative grid place-items-center shrink-0">
    <h1 className="flex items-center gap-1 text-[22px] font-semibold"><AeroMark size={16} />aero</h1>
    <button className="toggle absolute rounded-full grid place-items-center" onClick={toggle} ref={toggleRef}
      aria-label="Chat options" aria-controls="context" aria-expanded={open}>
      <ChevronRight size={23} strokeWidth={1.6} />
    </button>
  </header>;
}

function MessageActions({ text }: { text: string }) {
  const [vote, setVote] = useState(1);
  const [copied, setCopied] = useState("");
  useEffect(() => {
    if (!copied) return;
    const timer = setTimeout(() => setCopied(""), 2000);
    return () => clearTimeout(timer);
  }, [copied]);

  async function copy() {
    try {
      await navigator.clipboard.writeText(text);
      setCopied("Copied");
    } catch {
      setCopied("Copy unavailable");
    }
  }

  return <div className="actions flex flex-col items-center gap-2.5">
    <span className="mark grid place-items-center rounded-full"><AeroMark size={25} /></span>
    <div className="tools flex flex-col items-center rounded-full bg-white">
      <button aria-label="Copy response" onClick={copy}>{copied === "Copied" ? <Check size={20} /> : <Copy size={19} />}</button>
      <span role="status" className="absolute top-full text-xs whitespace-nowrap">{copied}</span>
      <button aria-label="Like" aria-pressed={vote === 1} onClick={() => setVote(vote === 1 ? 0 : 1)}>
        <ThumbsUp size={20} fill={vote === 1 ? "currentColor" : "none"} />
      </button>
      <button aria-label="Dislike" aria-pressed={vote === -1} onClick={() => setVote(vote === -1 ? 0 : -1)}>
        <ThumbsDown size={20} fill={vote === -1 ? "currentColor" : "none"} />
      </button>
    </div>
  </div>;
}

function ChatMessage({ message }: { message: Message }) {
  return <article aria-label={message.role === "user" ? "You" : "Aero"}>
    {message.gallery && <div className="gallery relative">
      <MessageActions text={message.text} />
      <ImageCarousel />
    </div>}
    <p className={"bubble " + message.role}>{message.text}</p>
  </article>;
}

type Send = { send: (text: string) => void };

function ChatComposer({ send }: Send) {
  const [draft, setDraft] = useState("");
  const [attachment, setAttachment] = useState("");
  const picker = useRef<HTMLInputElement>(null);

  function submit() {
    const text = [draft.trim(), attachment].filter(Boolean).join("\n");
    if (!text) return;
    send(text);
    setDraft("");
    setAttachment("");
  }

  return <form className="composer flex items-center shrink-0" onSubmit={e => { e.preventDefault(); submit(); }}>
    <input hidden type="file" ref={picker} onChange={e => {
      setAttachment(e.target.files?.[0]?.name ?? "");
      e.target.value = "";
    }} />
    <button type="button" aria-label="Attach file" className="attach" onClick={() => picker.current?.click()}>
      <Paperclip size={25} strokeWidth={1.45} />
    </button>
    <div className="relative flex-1 min-w-0">
      {attachment && <button type="button" className="attachment flex items-center" onClick={() => setAttachment("")}
        aria-label={"Remove " + attachment}><span className="truncate">{attachment}</span><X size={16} /></button>}
      <input value={draft} onChange={e => setDraft(e.target.value)} id="prompt" aria-label="Message Aero"
        autoComplete="off" placeholder="Ask aero anything..." className="w-full rounded-full" />
    </div>
    <motion.button type="submit" aria-label="Send message" className="send grid place-items-center rounded-full"
      whileTap={{ scale: 0.95 }}><ArrowUp size={23} strokeWidth={1.8} /></motion.button>
  </form>;
}

export function ChatWorkspace({ messages, send, ...controls }: Controls & Send & { messages: Message[] }) {
  const feed = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (feed.current) feed.current.scrollTop = feed.current.scrollHeight;
  }, [messages]);

  return <main className="workspace flex min-w-0 flex-1 flex-col">
    <ChatHeader {...controls} />
    <div className="feed flex flex-1 flex-col overflow-y-auto" ref={feed} role="log" aria-label="Messages">
      <div className="thread">
        {messages.map((message, i) => <ChatMessage message={message} key={i} />)}
      </div>
    </div>
    <ChatComposer send={send} />
  </main>;
}
