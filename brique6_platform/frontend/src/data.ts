export type Message = { role: "user" | "assistant"; text: string; gallery?: boolean };

export const bedroom: Message[] = [
  {
    role: "user",
    text: "Create a minimalist bedroom, with all walls painted in a muted olive green color. A floor-to-ceiling window on the left side of the room offers a view of the forest.",
  },
  {
    role: "assistant",
    text: "Here is the minimalist bedroom design with muted olive green walls, a view of the forest through a floor-to-ceiling window, and the oak wood bed with grey linen sheets. Let me know your thoughts!",
    gallery: true,
  },
];

export const history = [
  { title: "How do I reset my password?", reply: "Choose Forgot password on the sign-in page and follow the link in your email." },
  { title: "What’s on my schedule today, aero?", reply: "Your demo schedule includes a design review at 10 AM and a project check-in at 2 PM.", favorite: true },
  { title: "Remind me to submit the project report...", reply: "The project report is due on Friday. Would you like a checklist?" },
  { title: "Can you help me track my order?", reply: "You can follow the tracking link in your order confirmation email.", favorite: true },
  { title: "Schedule a dentist appointment for...", reply: "Which day would work best for your appointment?" },
  { title: "Remind me to call Sarah at 5 PM...", reply: "Would you like to include a note for the call?" },
];

export const collections = [
  { name: "Project Management", items: [history[2]] },
  { name: "Personal Assistant", items: history.slice(4) },
  { name: "Customer Support", items: [history[0], history[3]] },
];

export type Topic = (typeof history)[number];
