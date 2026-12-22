# What is System Data on a Mac, and why is it so big?

Open System Settings > General > Storage and you may see a grey bar called System Data that takes 50, 100 or even 200 GB. macOS does not say what is in it. This guide explains what it usually holds and what you can do about it.

## What System Data is

System Data is the "everything else" category. macOS sorts your disk into Applications, Documents, Photos and a few more. Whatever fits none of them lands in System Data.

That usually means:

- caches that apps and macOS keep to work faster
- data that apps store for themselves, such as settings, databases and downloads
- local Time Machine snapshots
- memory files that macOS writes when it runs low on memory
- logs, and leftovers from system updates
- iPhone and iPad backups

So a large System Data figure is often not the system at all. It is mostly things your apps keep.

## Why the number jumps around

Part of System Data is space that macOS frees by itself. Local Time Machine snapshots are the best example. macOS keeps them for about a day and removes them when it needs the space. Until then they count as used.

This is why the figure can drop by tens of gigabytes after a restart or a day later, without you doing anything.

## What you can safely do

Start with the steps that cannot hurt:

- Restart your Mac. This clears memory files and many temporary files.
- Empty the Trash. Files in the Trash still take space.
- In Finder, connect your iPhone, click it in the sidebar and choose Manage Backups. Old device backups can take many gigabytes.
- Check your Downloads folder for installers you have already used.

Then look at what apps keep. Most of it is in the Library folder inside your home folder, mainly in `Library/Caches` and `Library/Application Support`. Caches are made again when an app needs them, so they are the low-risk part. Quit the app first. Data in Application Support is different: it can hold your messages, mailboxes or settings, so look before you remove anything.

To see local snapshots, open Disk Utility, select your data volume and choose View > Show APFS Snapshots. You rarely need to delete them, because macOS removes them when space runs short.

## What you should leave alone

Do not delete things inside the System folder or the top-level Library folder. Do not remove files only because a cleaner app marked them as junk. If you don't know what something is, leave it.

## How Storage Atlas helps

Storage Atlas is a Mac app that answers this question after one scan. It splits your disk into plain parts:

- Your files
- Apps
- App data, which is most of what macOS counts as System Data
- macOS itself
- space macOS can free by itself
- space the scan can't see

It says so when it can't see part of the disk. The App Store version can't read some system areas, so it shows that part as one figure and does not guess what is inside.

Scanning and this answer are free. Finding the largest, forgotten and duplicate files and moving them to the Trash needs a one-time purchase. [See Storage Atlas](https://storage-atlas.github.io/).
