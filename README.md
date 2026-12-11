# Creative Poster Director

Creative Poster Director is an agent skill for turning a poster or editorial-cover brief into a visual idea, a layout, and a prompt or finished design. It works across event posters, exhibitions, campaigns, and book or magazine covers. An optional brand profile carries approved copy, colors, type, and assets into a project.

Use it to explore distinct concepts, direct a selected image, compile an image-generation prompt, or critique supplied artwork. Concept, prompt, and text-based critique workflows work with a text-only agent. Rendering and export depend on the image and layout tools your agent can access.

## Try it

> Use Creative Poster Director for a portrait poster for a neighborhood repair night. Give me three visually different concepts. Recommend one and show where the title, date, and location would sit. Keep the copy editable.

The [example workflows](skills/creative-poster-director/references/example-workflows.md) show an event poster and a prompt-only editorial cover. The [optional brand profile template](skills/creative-poster-director/references/art-direction.md#optional-project-profile) can be pasted into your brief.

## Install

### GitHub CLI

Use a GitHub CLI version that includes `gh skill`. Sign in with a GitHub account that has read access to this repository.

```sh
gh skill install ckyong826/creative-poster-director creative-poster-director --agent codex --scope user
```

For Claude Code, use `--agent claude-code`. To install for a single project, run the command inside that project's Git repository and use `--scope project`. [GitHub CLI skill installation](https://cli.github.com/manual/gh_skill_install)

### Manual install

Clone the repository into a directory outside your target project's skill folder. If the repository is private, use Git credentials with read access.

```sh
git clone https://github.com/ckyong826/creative-poster-director.git
```

Copy the whole `skills/creative-poster-director` directory from the checkout to one of the locations below. Keep the directory name and its `references` subdirectory together, with `SKILL.md` and `LICENSE` directly inside `creative-poster-director`.

| Agent | Project install | Personal install | Invoke in chat |
| --- | --- | --- | --- |
| Codex | `.agents/skills/creative-poster-director/` | `~/.agents/skills/creative-poster-director/` | `$creative-poster-director` followed by the brief |
| Claude Code | `.claude/skills/creative-poster-director/` | `~/.claude/skills/creative-poster-director/` | `/creative-poster-director` followed by the brief |

For a project install in PowerShell, run this from the directory containing your clone. Replace `C:\path\to\project` with your project path. For Claude Code, use `.claude\skills` in the first line. Choose a destination without an existing copy of the skill.

```powershell
$skillFolder = 'C:\path\to\project\.agents\skills'
New-Item -ItemType Directory -Path $skillFolder -Force | Out-Null
Copy-Item -LiteralPath '.\creative-poster-director\skills\creative-poster-director' `
  -Destination $skillFolder -Recurse
```

Start the agent in the target project. If the skill is missing from the selector or command list, confirm that the copied folder contains `SKILL.md` and restart the session. For another [Agent Skills-compatible client](https://agentskills.io/specification), use its documented directory and invocation method. [Codex skill locations](https://learn.chatgpt.com/docs/build-skills) · [Claude Code skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load)

## Evaluate

The [manual evaluation guide](evals/README.md) has a scoring rubric and cases covering concept diversity, print handoff, exact multilingual copy, revision, and routing. It works without an evaluation service.

## Research and license

- Anthropic's Canvas Design skill explores how design philosophy informs a static composition. [Canvas Design on GitHub](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md)
- OpenAI's ImageGen skill covers image-generation and edit workflows with tool-specific controls. [ImageGen on GitHub](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md)
- The repository uses the Agent Skills folder and frontmatter format, with reference guides loaded on demand. [Agent Skills specification](https://agentskills.io/specification)

The original instructions, examples, and evaluation material are distributed under the [MIT License](LICENSE). The linked projects have their own license terms.
