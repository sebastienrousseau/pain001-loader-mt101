# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Unix install contract for pain001-loader-mt101 (GNU make reads GNUmakefile first).
#
#   make DESTDIR=/tmp/stage install   stage licences and doc files under DESTDIR/PREFIX
#   make DESTDIR=/tmp/stage uninstall remove staged files
#   make install                      (without DESTDIR/PREFIX) build .venv for development

GNUMAKEFILE_LOADED := 1
include Makefile

PREFIX  ?= /usr/local
DOCDIR  ?= $(PREFIX)/share/doc/pain001-loader-mt101
LICDIR  ?= $(PREFIX)/share/licenses/pain001-loader-mt101
INSTALL ?= install

.PHONY: all install uninstall

all: test

ifeq ($(origin DESTDIR)$(origin PREFIX),filefile)
install: dev-install ## Build .venv from hash-pinned requirements (or stage when DESTDIR/PREFIX is set)
else
install: ## Stage package documentation and licences under DESTDIR/PREFIX
	$(INSTALL) -d $(DESTDIR)$(DOCDIR) $(DESTDIR)$(LICDIR)
	$(INSTALL) -m 644 README.md CHANGELOG.md $(DESTDIR)$(DOCDIR)/
	$(INSTALL) -m 644 LICENSE LICENSE-APACHE LICENSE-MIT $(DESTDIR)$(LICDIR)/
endif

uninstall: ## Remove files staged under DESTDIR/PREFIX
	rm -f $(DESTDIR)$(DOCDIR)/README.md $(DESTDIR)$(DOCDIR)/CHANGELOG.md \
		$(DESTDIR)$(LICDIR)/LICENSE $(DESTDIR)$(LICDIR)/LICENSE-APACHE \
		$(DESTDIR)$(LICDIR)/LICENSE-MIT
