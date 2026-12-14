// ASCII Roguelike entrypoint: prints the game page path for the harness.
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
const here = dirname(fileURLToPath(import.meta.url));
console.log(join(here, "index.html"));
