import type { Metadata } from "next";
import "./globals.css";
import ChatbotWidget from "../components/chatbot-widget";

export const metadata: Metadata = {
  title: "Veridian Ai",
  description: "Created by Afrah",
  generator: "",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>
        {children}
        <ChatbotWidget />
      </body>
    </html>
  );
}
