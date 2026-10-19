import { run, claudeCode } from "@ai-hero/sandcastle";
import { docker } from "@ai-hero/sandcastle/sandboxes/docker";

// Runs ticket #2 in an isolated Docker sandbox.
// Run with: npx tsx .sandcastle/main.mts

await run({
  agent: claudeCode("claude-opus-4-8"),
  sandbox: docker(),
  // Commit to a separate branch so nothing touches mision-1 until reviewed.
  branchStrategy: { type: "branch", branch: "agent/ticket-2" },
  promptFile: "./.sandcastle/prompt.md",
});