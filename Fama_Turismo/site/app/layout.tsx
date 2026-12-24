import type { Metadata, Viewport } from "next";
import localFont from "next/font/local";
import "./globals.css";
import { Header } from "@/components/Header";
import { Footer } from "@/components/Footer";
import { WhatsFlutuante } from "@/components/WhatsFlutuante";
import { Cookies } from "@/components/Cookies";
import { ld, jsonLdAgencia } from "@/lib/seo";

const jakarta = localFont({
  src: [
    { path: "./fonts/PlusJakartaSansMedium.woff2", weight: "500" },
    { path: "./fonts/PlusJakartaSansSemiBold.woff2", weight: "600" },
    { path: "./fonts/PlusJakartaSansBold.woff2", weight: "700" },
    { path: "./fonts/PlusJakartaSansExtraBold.woff2", weight: "800" },
  ],
  variable: "--f-titulo",
  display: "swap",
});
const inter = localFont({
  src: [
    { path: "./fonts/Inter.woff2", weight: "400" },
    { path: "./fonts/InterMedium.woff2", weight: "500" },
    { path: "./fonts/InterSemiBold.woff2", weight: "600" },
  ],
  variable: "--f-texto",
  display: "swap",
});

export const metadata: Metadata = {
  metadataBase: new URL("https://famaturismooficial.com.br"),
  title: { default: "Fama Turismo · Excursões e bate-voltas saindo de Salvador", template: "%s · Fama Turismo" },
  description: "Excursões e bate-voltas saindo de Salvador com ônibus confortável, guia local e coordenador. Xingó, Porto Seguro, Praia do Saco e muito mais. A experiência começa antes do embarque.",
  icons: { icon: [{ url: "/favicon.svg", type: "image/svg+xml" }, { url: "/favicon.ico" }], apple: "/apple-touch-icon.png" },
  openGraph: { type: "website", locale: "pt_BR", siteName: "Fama Turismo", images: ["/fotos/praia.jpg"] },
  alternates: { canonical: "/" },
};
export const viewport: Viewport = { themeColor: "#142A43" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="pt-BR" className={`${jakarta.variable} ${inter.variable}`}>
      <body>
        <script type="application/ld+json" dangerouslySetInnerHTML={ld(jsonLdAgencia())} />
        <Header />
        <main>{children}</main>
        <Footer />
        <WhatsFlutuante />
        <Cookies />
      </body>
    </html>
  );
}
