# Why a developer's Mac fills up, and what is safe to clear

If you write software on your Mac, a large part of your disk is probably build output, package caches and old simulators. Most of it can be made again. This guide lists the usual places, what each one is, and what happens if you remove it.

## Xcode

- `~/Library/Developer/Xcode/DerivedData` holds build products and indexes. You can remove it. The next build takes longer, because Xcode makes it again.
- `~/Library/Developer/Xcode/iOS DeviceSupport` holds debug symbols copied from each device and iOS version you connected. Xcode copies them again the next time that device connects.
- `~/Library/Developer/CoreSimulator` holds simulators and their data. Run `xcrun simctl delete unavailable` to remove simulators that your current Xcode can no longer use.
- `~/Library/Developer/Xcode/Archives` holds the builds you archived. Keep the archives of versions you released: you need them to read crash reports from those versions.

## JavaScript

- `node_modules` folders hold a project's dependencies. You can remove one in a project you are not working on. `npm install`, `yarn` or `pnpm install` brings it back.
- The npm cache is in `~/.npm`. Clear it with `npm cache clean --force`. Packages download again when needed.
- pnpm keeps one shared store. Run `pnpm store prune` to remove packages that no project uses.

Be careful with a `node_modules` folder that is not in one of your projects. Apps and editor extensions ship their own copies, and removing those breaks them.

## Other build tools

- Gradle keeps downloads and build caches in `~/.gradle/caches`. They are downloaded or built again on the next build.
- Many command-line tools keep caches in `~/.cache`. Each tool recreates what it needs.
- Homebrew keeps old versions and downloads. Run `brew cleanup` to remove them.

## Docker

Images, stopped containers and build cache add up quickly. Run `docker system df` to see how much each part takes. `docker system prune` removes stopped containers, unused networks, dangling images and build cache. Read its warning before you confirm, because it does not go to the Trash.

## A few rules that prevent accidents

- Remove caches and build output, not source. If a folder is under version control, check that your work is pushed first.
- Quit Xcode and other tools before you remove their folders.
- Prefer the tool's own cleanup command when it has one. It knows what is still in use.

## How Storage Atlas helps

Storage Atlas scans your Mac and groups these places for you: Xcode build products, device support files, simulator caches, app caches, the npm cache, Gradle caches, tool caches, pnpm stores, `node_modules` folders in your projects, and installers in Downloads. Each group shows its size and what happens if you remove it.

It leaves out `node_modules` folders that belong to apps, and it does not touch Docker, Homebrew or Xcode archives. Items go to the Trash only after you review them, and you can put them back in the same session.

Scanning is free. The cleanup groups and Move to Trash need a one-time purchase, with a free 1-day trial. [See Storage Atlas](https://storage-atlas.github.io/).
