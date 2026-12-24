import "@fontsource-variable/inter/index.css";
import "./globals.css";
export const metadata = {
  title: "ILIACode · Platform",
  description: "AI coding workspace",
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
