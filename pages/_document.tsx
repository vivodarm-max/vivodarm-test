import { Html, Head, Main, NextScript } from 'next/document'

export default function Document() {
  return (
    <Html lang="de">
      <Head>
        <meta charSet="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <meta name="description" content="Finde heraus, welcher Reizdarm-Typ du bist. Personalisierte Analyse und Lösungen für deine Symptome." />
        <meta name="keywords" content="Reizdarm, IBS, Test, Diagnose, Gesundheit" />
        <meta name="author" content="VivoDarm" />
        <link rel="icon" href="/favicon.ico" />
      </Head>
      <body>
        <Main />
        <NextScript />
      </body>
    </Html>
  )
}
