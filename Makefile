APP_NAME = myhealth
ENTRY = main.py
INSTALL_DIR = $(HOME)/.local/bin

.PHONY: setup build install uninstall run clean

setup:
	chmod +x install.sh
	./install.sh
.env:
	@echo "Error: .env not found run 'make setup' first to configure MariaDB and generate .env"
	@exit 1
build: .env
	uv run pyinstaller --onefile --name $(APP_NAME) --add-data ".env:." $(ENTRY)
	rm -rf build $(APP_NAME).spec
install: build
	mkdir -p $(INSTALL_DIR)
	cp dist/$(APP_NAME) $(INSTALL_DIR)/$(APP_NAME)
	chmod +x $(INSTALL_DIR)/$(APP_NAME)
	@echo "installed to $(INSTALL_DIR)/$(APP_NAME)"
uninstall:
	rm -f $(INSTALL_DIR)/$(APP_NAME)
	@echo "Removed $(INSTALL_DIR)/$(APP_NAME)"
run: .env
	uv run $(ENTRY)
clean:
	rm -rf build dist *.spec
