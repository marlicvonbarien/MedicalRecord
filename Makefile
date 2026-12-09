APP_NAME = myhealth
ENTRY = main.py
INSTALL_DIR = $(HOME)/.local/bin

.PHONY: build install uninstall run clean

build: 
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
run:
	uv run $(ENTRY)
clean:
	rm -rf build dist *.spec
