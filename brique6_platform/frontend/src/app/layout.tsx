import "@fontsource-variable/inter/index.css";
import "./globals.css";

export const metadata = { title: "aero", description: "Aero assistant preview" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return <html lang="en"><body>{children}</body></html>;
}
