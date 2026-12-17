# Creative Poster Director

Turn an article or event brief into a poster or cover with **Codex** or **Claude Code**. Start with a visual metaphor, work out where the headline goes, then generate the artwork or take the prompt to an image tool.

[![GoCode pixel mascot alongside the headline “How I Built a Coding Harness from Scratch” and an exploded illustration of a vintage terminal.](showcase/gocode.jpg)](https://www.linkedin.com/pulse/experience-sharing-how-build-coding-harness-like-claude-kee-yong-yuykc/)

**GoCode’s debut** · The article asks what happens behind a terminal prompt. Lifting the monitor off the keyboard makes room to show the machinery between them. [Read the GoCode article on LinkedIn ↗](https://www.linkedin.com/pulse/experience-sharing-how-build-coding-harness-like-claude-kee-yong-yuykc/)

## Install

Run in the project where you want the skill (works with Codex, Claude Code, Gemini CLI, OpenCode, Cursor, and other Agent Skills clients):

```sh
npx skills add ckyong826/creative-poster-director --skill creative-poster-director
```

For Codex use `$creative-poster-director`. For Claude Code use `/creative-poster-director`.

Or choose a standalone installer for your agent. For the **Windows launcher**, open the downloaded file with a recent GitHub CLI installed and signed in. For the **offline ZIP**, extract the folder and open the installer for your platform. Private downloads require repository access.

| Agent | Windows launcher | Offline ZIP | Invoke in a new chat |
| --- | --- | --- | --- |
| **Codex** | [Download for Codex](https://github.com/ckyong826/creative-poster-director/releases/latest/download/creative-poster-director-codex.cmd) | [Get Codex ZIP](https://github.com/ckyong826/creative-poster-director/releases/latest/download/creative-poster-director-codex.zip) | `$creative-poster-director` |
| **Claude Code** | [Download for Claude Code](https://github.com/ckyong826/creative-poster-director/releases/latest/download/creative-poster-director-claude-code.cmd) | [Get Claude Code ZIP](https://github.com/ckyong826/creative-poster-director/releases/latest/download/creative-poster-director-claude-code.zip) | `/creative-poster-director` |

The ZIP contains a `.cmd` installer for Windows and a `.command` installer for macOS. On Linux, run the `.command` file with `sh`. Both installers copy the skill to your personal skills folder and preserve an existing installation. [Inspect the installer source](installers/)

<details>
<summary>Install from the terminal or copy the skill manually</summary>

### Codex

```sh
gh skill install ckyong826/creative-poster-director creative-poster-director --agent codex --scope user
```

### Claude Code

```sh
gh skill install ckyong826/creative-poster-director creative-poster-director --agent claude-code --scope user
```

For one project, run the command in its Git repository with `--scope project`. [GitHub CLI installation guide](https://cli.github.com/manual/gh_skill_install)

For a manual install, copy the entire [creative-poster-director folder](skills/creative-poster-director/) into the skills directory for your agent. Keep `SKILL.md`, `LICENSE` and `references/` together.

| Agent | Personal directory | Project directory |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load) | `~/.claude/skills/` | `.claude/skills/` |

</details>

## Try it with your own article

Attach the article and any required artwork. Invoke the skill with the command above, followed by a brief like this one.

> Design a 1920 × 1080 LinkedIn cover for this article. Brainstorm three ways to illustrate the main idea. Pick the one that reads best on a phone and explain why. Use my supplied mascot beside the GoCode name in one corner. Keep the headline short, generate the cover, and check it at feed size.

A text-only agent can deliver concepts, a layout and an image prompt. To render and inspect a finished cover, enable image and layout tools in your agent. Add the [optional brand profile](skills/creative-poster-director/references/art-direction.md#optional-project-profile) to specify colors, fonts or exact wording.

## More cover examples

| What happens to context? | Who decides what an AI agent sees? | Beyond the Context Window |
| --- | --- | --- |
| [![A wooden loom weaves cobalt threads from individual tokens into fabric. An orange stitch marks the newest output.](showcase/context-loom.jpg)](https://www.linkedin.com/pulse/what-actually-happens-when-we-send-context-llm-chuah-kee-yong-efwec/) | [![A white horse wears a red harness. A map inside its head shows two paths through the mountains.](showcase/agent-map.jpg)](showcase/agent-map.jpg) | [![A swallow flies through a window carrying a single orange note from a vast library.](showcase/messenger-swallow.jpg)](showcase/messenger-swallow.jpg) |
| **The token loom.** Crossing threads show connections among input tokens. A new orange stitch joins the fabric. [Read the article on LinkedIn ↗](https://www.linkedin.com/pulse/what-actually-happens-when-we-send-context-llm-chuah-kee-yong-efwec/) | **Cover concept.** The horse represents the model. A harness sets boundaries, and a map supplies context. The horse still chooses the path. [View the illustration](showcase/agent-map.jpg) | **The messenger swallow.** The library holds the full history. The swallow brings just the evidence the agent needs through the context window. [View the illustration](showcase/messenger-swallow.jpg) |

Explore [Chuah Kee Yong’s LinkedIn articles](https://www.linkedin.com/in/chuah-kee-yong-24524b257/recent-activity/articles/) or see the [worked examples](skills/creative-poster-director/references/example-workflows.md) for an event poster and an editorial cover prompt.

## Evaluate

The [manual evaluation guide](evals/README.md) has a scoring rubric and cases covering concept diversity, print handoff, exact multilingual copy, revision, and routing. It works without an evaluation service.

## Research and license

- Anthropic's Canvas Design skill explores how design philosophy informs a static composition. [Canvas Design on GitHub](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md)
- OpenAI's ImageGen skill covers image-generation and edit workflows with tool-specific controls. [ImageGen on GitHub](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md)
- The repository uses the Agent Skills folder and frontmatter format, with reference guides loaded on demand. [Agent Skills specification](https://agentskills.io/specification)

The original instructions, examples, and evaluation material are distributed under the [MIT License](LICENSE). The linked projects have their own license terms.

The showcase images and GoCode mascot are separate from the MIT-licensed skill materials.
