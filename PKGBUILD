# SPDX-License-Identifier: MIT
# The default agent skills of Omamobile. Only text files: no services, no
# scripts, nothing that runs as root.
pkgname=omamobile-skills
pkgver=$(cat "${startdir:-.}/version")
pkgrel=1
pkgdesc="Omamobile default agent skills"
arch=(any)
url="https://github.com/paranoidsp/omamobile-skills"
license=(MIT)
conflicts=('omamobile-settings<0.2.0-69')
optdepends=('omamobile-settings: links the skills into each agent at login (omamobile-skills-link)'
            'github-cli: sending feedback as an issue')

check() {
  "$startdir/test/all"
}

package() {
  "$startdir/install" "$pkgdir"
}
