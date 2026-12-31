import "@fontsource-variable/inter/index.css";
import "./globals.css";

export const metadata = {
  title: "ILIACode · Coding Workspace",
  description: "Sovereign AI coding assistant platform (Brique 6)",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
