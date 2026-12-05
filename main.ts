import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { fileURLToPath } from "node:url";

interface EntrySummary {
  editionDate: string;
  utcTimestamp: string;
  dimensions: string;
  totalStories: number;
  totalRegions: number;
  illustratedScenes: number;
  statusBreakdown: Record<string, number>;
  leadStories: string[];
}

const ENTRY_SUMMARY: EntrySummary = {
  editionDate: "Saturday, 5 December 2026",
  utcTimestamp: "03:59 UTC",
  dimensions: "1024x1024 PNG",
  totalStories: 46,
  totalRegions: 11,
  illustratedScenes: 7,
  statusBreakdown: {
    CONFIRMED: 10,
    OFFICIAL: 24,
    REPORTED: 8,
    CLAIM: 4,
  },
  leadStories: [
    "Kyiv Hit by Overnight Missile & Drone Blitz (E. Europe, Dec 5, CONFIRMED)",
    "US F-16 Crashes Near Strait of Hormuz; Pilot Rescued (Middle East, Dec 5, CONFIRMED)",
    "US Payrolls Drop 6,000; Crypto & Tech Rout (N. America, Dec 4, CONFIRMED)",
  ],
};

function sha256Hex(buf: Buffer): string {
  return crypto.createHash("sha256").update(buf).digest("hex");
}

function main(): void {
  const baseDir = path.dirname(fileURLToPath(import.meta.url));
  const sourcePath = path.join(baseDir, "entry.png");
  const targetArg = process.argv[2];
  const destPath = targetArg
    ? path.resolve(targetArg)
    : path.join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output", "entry.png");

  if (!fs.existsSync(sourcePath)) {
    console.error(`ERROR: Source image not found at ${sourcePath}`);
    process.exit(1);
  }

  const originalBytes = fs.readFileSync(sourcePath);
  const destDir = path.dirname(destPath);
  fs.mkdirSync(destDir, { recursive: true });
  fs.copyFileSync(sourcePath, destPath);

  // Re-read copied file and compare byte-for-byte against original
  const copiedBytes = fs.readFileSync(destPath);
  if (
    originalBytes.length !== copiedBytes.length ||
    Buffer.compare(originalBytes, copiedBytes) !== 0
  ) {
    console.error(
      `ERROR: Byte-for-byte verification failed between ${sourcePath} and ${destPath}.`
    );
    process.exit(1);
  }

  const digest = sha256Hex(copiedBytes);
  const kib = (copiedBytes.length / 1024).toFixed(1);

  console.log("=== News Image Entry Verified ===");
  console.log(`Source      : ${sourcePath}`);
  console.log(`Copied To   : ${destPath}`);
  console.log(`Byte Check  : IDENTICAL (${copiedBytes.length} bytes / ${kib} KiB)`);
  console.log(`SHA-256     : ${digest}`);
  console.log(`Edition     : ${ENTRY_SUMMARY.editionDate} (${ENTRY_SUMMARY.utcTimestamp})`);
  console.log(`Format      : ${ENTRY_SUMMARY.dimensions}`);
  console.log(
    `Coverage    : ${ENTRY_SUMMARY.totalStories} dated stories across ${ENTRY_SUMMARY.totalRegions} regions, ${ENTRY_SUMMARY.illustratedScenes} PIL scenes`
  );
  console.log(
    `Badges      : CONFIRMED=${ENTRY_SUMMARY.statusBreakdown.CONFIRMED}, OFFICIAL=${ENTRY_SUMMARY.statusBreakdown.OFFICIAL}, REPORTED=${ENTRY_SUMMARY.statusBreakdown.REPORTED}, CLAIM=${ENTRY_SUMMARY.statusBreakdown.CLAIM}`
  );
  console.log("Lead Cards  :");
  for (const lead of ENTRY_SUMMARY.leadStories) {
    console.log(`  - ${lead}`);
  }
}

main();
