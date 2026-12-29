import { useState } from "react";
import { RagPage } from "../features/rag/RagPage";
import { SalesPage } from "../features/sales/SalesPage";
import { TextPage } from "../features/text/TextPage";
import { VisionPage } from "../features/vision/VisionPage";

const PAGES = {
  Metin: TextPage,
  Satış: SalesPage,
  Görüntü: VisionPage,
  Sohbet: RagPage,
};
type PageName = keyof typeof PAGES;

export function App() {
  const [active, setActive] = useState<PageName>("Metin");
  const Page = PAGES[active];

  return (
    <main>
      <h1>Yapay Zeka Eğitimi</h1>
      <nav>
        {(Object.keys(PAGES) as PageName[]).map((name) => (
          <button key={name} aria-current={name === active ? "page" : undefined} onClick={() => setActive(name)}>
            {name}
          </button>
        ))}
      </nav>
      <Page />
    </main>
  );
}
