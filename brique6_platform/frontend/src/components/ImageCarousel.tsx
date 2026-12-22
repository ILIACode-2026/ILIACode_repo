import Image from "next/image";
import { useState } from "react";
import { motion } from "framer-motion";

const photos = [
  { file: "bed", alt: "Oak bed and grey sheets beside a forest window" },
  { file: "wall", alt: "Olive panelled wall behind the bed" },
  { file: "forest", alt: "Sunlight through the pine forest facing the bedroom" },
];

export function ImageCarousel() {
  const [current, setCurrent] = useState(0);
  function move(step: number) {
    setCurrent(i => (i + step + photos.length) % photos.length);
  }

  return (
    <div className="carousel" role="group" aria-roledescription="carousel" aria-label="Bedroom designs"
      onKeyDown={e => {
        if (e.key === "ArrowLeft") move(-1);
        if (e.key === "ArrowRight") move(1);
      }}>
      <span className="sr-only" aria-live="polite">{photos[current].alt}</span>
      {photos.map(({ file, alt }, i) => {
        const offset = (i - current + 4) % 3 - 1;
        return (
          <motion.button key={file} initial={false}
            aria-label={offset < 0 ? "Previous design" : offset > 0 ? "Next design" : "Cycle designs"}
            className="photo absolute inset-0 overflow-hidden"
            data-center={offset === 0}
            animate={{
              x: offset * 32 + "%", y: offset ? "0.5%" : "0%",
              rotate: offset * 3, scale: offset ? 0.83 : 1, opacity: offset ? 0.79 : 1,
            }}
            transition={{ type: "spring", stiffness: 280, damping: 28 }}
            onClick={() => move(offset || 1)}>
            <Image src={"/" + file + ".webp"} alt={alt} width={623} height={623} unoptimized loading="eager" />
          </motion.button>
        );
      })}
    </div>
  );
}
