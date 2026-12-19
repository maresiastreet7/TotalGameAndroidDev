"""Build argument lists for noninteractive coding agents."""

CLAUDE_TOOLS = "Read,Glob,Grep,Edit,Write"


def agent_command(provider: str, prompt: str) -> list[str]:
    if provider == "codex":
        return ["codex", "exec", "--sandbox", "workspace-write", "--skip-git-repo-check", prompt]
    if provider == "claude":
        # --tools limits availability. --allowedTools grants noninteractive permission.
        # End both variadic options before passing the prompt.
        return [
            "claude", "--print", "--restricted", "--strict-mcp-config",
            "--tools", CLAUDE_TOOLS, "--allowedTools", CLAUDE_TOOLS, "--", prompt,
        ]
    raise ValueError(f"Proveedor desconocido / Unknown provider: {provider}")
