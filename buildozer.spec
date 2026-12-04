
[app]

# MER PLATES application
title = MER PLATES
package.name = merplates
package.domain = org.merplates

# Application source
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas
source.exclude_dirs = backups,docs,evidence,tests,supabase,wheelhouse,bin,__pycache__
source.exclude_patterns = test_*.py

# Application version
version = 0.1

# Python and Android dependencies
requirements = python3,kivy,certifi

# Screen configuration
orientation = portrait
fullscreen = 0

# Android permissions
android.permissions = INTERNET

# Android architecture
android.archs = arm64-v8a

# Android backup
android.allow_backup = False

# macOS configuration
osx.kivy_version = 2.2.0

# iOS configuration
ios.kivy_ios_url = https://github.com/kivy/kivy-ios
ios.kivy_ios_branch = master
ios.ios_deploy_url = https://github.com/phonegap/ios-deploy
ios.ios_deploy_branch = 1.12.2
ios.codesign.allowed = false


[buildozer]

# Build logging
log_level = 2

# Warn if running as root
warn_on_root = 1
