APK ?= .workspace/bin/Viajando - v6.4.0.apk
.PHONY: help verify decompile stats progress inventory search search-smali search-all

help: ## Show available targets
	@echo "Viajando RE Toolchain"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-18s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "Variables:"
	@echo "  APK=<path>   Target APK file (default: $(APK))"
	@echo "  Q=<pattern>  Search pattern for grep"

decompile: ## Stage under .workspace/ with src/ (JADX), smali/ (Apktool), app/ (resources)
	@python3 scripts/extract.py decompile "$(APK)"

verify: ## Check pinned APK SHA-256
	@python3 scripts/extract.py verify "$(APK)"

stats: ## Show reconstruction links and inconsistencies (not completion percentage)
	@bash scripts/mapping-stats.sh

inventory: ## Save exact source-to-clean review queue in .workspace/
	@bash scripts/mapping-stats.sh --output .workspace/reconstruction-inventory.json
	@python3 scripts/update-progress.py

progress: ## Refresh README bar from completed TODO tasks
	@python3 scripts/update-progress.py

search: ## Search decompiled Java source (Q="pattern")
	@bash scripts/search-strings.sh "$(Q)" --java

search-smali: ## Search smali disassembly (Q="pattern")
	@bash scripts/search-strings.sh "$(Q)" --smali

search-all: ## Search both Java and smali (Q="pattern")
	@bash scripts/search-strings.sh "$(Q)" --both
