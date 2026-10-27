import { run, claudeCode } from "@ai-hero/sandcastle";
import { docker } from "@ai-hero/sandcastle/sandboxes/docker";

// Runs one ticket in an isolated Docker sandbox.
// Before running: copy the issue body AND its comments (with --comments, gh prints only the comments):
//   gh issue view <n> > .sandcastle/issue-<n>.md
//   gh issue view <n> --comments >> .sandcastle/issue-<n>.md
// Check the file is not empty, then commit it, so the sandbox can see it.
// Run with: npx tsx .sandcastle/main.mts

const TICKET = "9";

await run({
  agent: claudeCode("claude-opus-4-8"),
  sandbox: docker(),
  // Each ticket gets its own branch so nothing touches mision-1 until reviewed.
  branchStrategy: { type: "branch", branch: `agent/ticket-${TICKET}` },
  promptFile: "./.sandcastle/prompt.md",
  promptArgs: { TICKET },
});