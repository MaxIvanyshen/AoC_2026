# Settings live in local.mk (git-ignored), e.g.:  AGENT=pi
-include local.mk
AGENT        ?= pi
CLAUDE_MODEL ?= sonnet
PI_PROVIDER  ?= opencode-go
PI_MODEL     ?= deepseek-v4.1-flash
PROMPT       := Use the ./.claude/skills/aoc-readme skill to update README.md. Never read input.txt.

.PHONY: readme
readme:  ## refresh the README progress table with $(AGENT)
	@command -v $(AGENT) >/dev/null || { echo "$(AGENT) not found"; exit 1; }
ifeq ($(AGENT),claude)
	claude -p "$(PROMPT)" --model $(CLAUDE_MODEL) \
	  --allowedTools "Read" "Edit" "Glob" \
	  --disallowedTools "Bash" "Read(**/input.txt)"
else ifeq ($(AGENT),pi)
	pi -p "$(PROMPT)" --no-session --skill .claude/skills/aoc-readme \
	  --tools read,edit,ls,find $(if $(PI_PROVIDER),--provider $(PI_PROVIDER)) $(if $(PI_MODEL),--model $(PI_MODEL))
else
	$(error AGENT must be 'claude' or 'pi', got '$(AGENT)')
endif
