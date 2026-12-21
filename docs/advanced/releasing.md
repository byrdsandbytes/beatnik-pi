# Releasing Beatnik OS

This page is for maintainers. It explains how a new Beatnik OS image gets from a git tag into Raspberry Pi Imager, and what to do when something goes wrong.

## How it fits together

A release goes through two GitHub Actions workflows and one pull request:

| Step | Who | What happens |
| --- | --- | --- |
| 1. Tag and push | You | `npm version patch` bumps `package.json`, commits and tags `v0.9.0`; then `git push --follow-tags` |
| 2. Build | [`build-image.yml`](https://github.com/byrdsandbytes/beatnik-pi/blob/master/.github/workflows/build-image.yml) | Builds the Bookworm and the Trixie image in parallel (about 15 minutes) and creates a **draft** release with four files: `beatnik-os-v0.9.0.img.xz`, `beatnik-os-v0.9.0-trixie.img.xz` and a `.meta.json` next to each (sizes and SHA256 checksums). |
| 3. Publish | You | Open the draft on GitHub and click **Publish release**. |
| 4. Verify and open PR | [`publish-repo-json.yml`](https://github.com/byrdsandbytes/beatnik-pi/blob/master/.github/workflows/publish-repo-json.yml) | Downloads the published images, checks each against its `meta.json`, adds both to `beatnik-repo.json` and opens a pull request `chore/repo-json-v0.9.0`. |
| 5. Merge | You | Merge the pull request. From then on, Raspberry Pi Imager offers the new version. |

`beatnik-repo.json` is the list Raspberry Pi Imager reads. It holds the download link and the checksums of every image. Imager downloads the image, computes its SHA256 and compares it with the value in `beatnik-repo.json`. If the two differ, the installation fails. Most of the rules below exist to keep these two in sync.

## Two images per release: Bookworm and Trixie

Every build produces two images from the same commit. The version in the file names is always the pushed tag:

| Image | Based on | File | Name in Raspberry Pi Imager |
| --- | --- | --- | --- |
| Bookworm | Raspberry Pi OS Lite, Debian 12 | `beatnik-os-v0.9.0.img.xz` | `Beatnik OS v0.9.0` |
| Trixie | Raspberry Pi OS Lite, Debian 13 | `beatnik-os-v0.9.0-trixie.img.xz` | `Beatnik OS v0.9.0 (Trixie, unstable)` |

The Bookworm image is the default and is built exactly as before, by `ci/provision.sh`. The Trixie image is built by its own script, `ci/provision-trixie.sh`, so a change for Trixie can never break the Bookworm build. See [`ci/README.md`](https://github.com/byrdsandbytes/beatnik-pi/blob/master/ci/README.md) for how the two scripts relate.

If the Trixie build fails, the draft release is still created with the Bookworm image only, and the workflow run is marked failed. You can publish the draft as a Bookworm-only release, or fix the Trixie build and re-run the workflow before publishing.

The Trixie entry is labelled unstable in its name and description in Raspberry Pi Imager. If you do not want to offer it at all yet, remove its entry from the `beatnik-repo.json` pull request before merging. The image stays downloadable from the GitHub release either way.

## Releasing a new version

The version lives in `package.json` and is the single source of truth. `npm version` bumps it, commits that change and creates the matching `v<version>` tag in one step. The build refuses a tag that does not match `package.json`.

1. Make sure everything you want to ship is merged into `master`.
2. Optional but recommended: do a [test build](#test-builds) first and flash it.
3. Bump the version on a release branch. The working tree must be clean.

   ```bash
   git switch master
   git pull
   git switch -c release/next
   npm version patch        # or: minor, major, or an exact version such as 1.0.0
   ```

   This commits `chore: release v0.9.0` and creates the annotated tag `v0.9.0`. Nothing is pushed yet.

4. Push the branch and the tag yourself. The tag push starts the build.

   ```bash
   git push -u origin HEAD --follow-tags
   ```

   Open a pull request for the release branch so the version bump lands on `master`.

5. Wait for **Build Beatnik OS Image** to finish under the Actions tab.
6. Go to **Releases**, open the draft `Beatnik OS v0.9.0`, write the release notes and click **Publish release**.
7. Wait for **Publish beatnik-repo.json** to finish. It opens a pull request named `chore: add v0.9.0 to beatnik-repo.json`.
8. Before merging, you can test the exact result: check out the PR branch and point Raspberry Pi Imager at its `beatnik-repo.json`.
9. Merge both pull requests: the release branch and the `beatnik-repo.json` one.

## Test builds

Go to Actions, then **Build Beatnik OS Image**, then **Run workflow**, and pick your branch. You can give the image a label, otherwise it is called `test-<commit>`.

A test build never creates or changes a release. When it finishes, the run page has three downloads:

- the Bookworm `.img.xz` image with its `meta.json`, to flash with Raspberry Pi Imager ("Use custom")
- the Trixie `-trixie.img.xz` image with its `meta.json`
- `beatnik-repo-preview`, containing both `meta.json` files and a preview of `beatnik-repo.json`

Downloads are kept for 7 days.

## Prereleases

A tag with a suffix, such as `v0.9.0-rc1` or `v0.9.0-beta.2`, creates a draft marked as a prerelease. Create one with `npm version prerelease --preid rc` or `npm version 0.9.0-rc1`. Publishing it makes the image downloadable from GitHub, but `beatnik-repo.json` is not changed, so Raspberry Pi Imager will not offer it.

## Rules

- **Only release by pushing a tag created with `npm version`.** Do not create releases by hand on the GitHub releases page. A release created there with a new tag starts a second build. Do not create tags with `git tag` either: the build refuses a tag that does not match `package.json`.
- **A published release is final.** Never upload, replace or delete files on a published release. If an image turns out to be broken, fix it and release a new patch version (for example `v0.9.1`). The build workflow refuses to upload to a published release.
- **Before publishing, the draft is yours to redo.** If a build fails or the draft image is bad, you can re-run the build, or delete the draft and the tag and start again:

  ```bash
  git push --delete origin v0.9.0
  git tag -d v0.9.0
  ```

  Then reset or amend the `chore: release v0.9.0` commit, or run `npm version` again from the previous version.

## One-time repository setup

`master` is protected, so the workflow opens a pull request instead of pushing. GitHub only allows this when **Settings, Actions, General, "Allow GitHub Actions to create and approve pull requests"** is enabled.

## Troubleshooting

### Raspberry Pi Imager: "SHA256 mismatch" / "SHA256-Hash stimmt nicht überein"

The file on the release is not the one `beatnik-repo.json` describes. This happens when the release files were replaced after the checksums were recorded, for example by a second build. The safeguards above now prevent this. Do not fix it by editing the checksums by hand. Tag a new patch version instead.

To check a release yourself:

```bash
curl -L -O https://github.com/byrdsandbytes/beatnik-pi/releases/download/v0.9.0/beatnik-os-v0.9.0.img.xz
shasum -a 256 beatnik-os-v0.9.0.img.xz        # compare with image_download_sha256
xz -dc beatnik-os-v0.9.0.img.xz | shasum -a 256  # compare with extract_sha256
```

### "Publish beatnik-repo.json" failed at "Verify release images match metadata"

One of the images on the release does not match its `meta.json`. The log names the file. Do not merge or create a `beatnik-repo.json` entry for this release. Release a new patch version.

### "Publish beatnik-repo.json" failed or never ran

Run it by hand: Actions, then **Publish beatnik-repo.json**, then **Run workflow**, and enter the tag (for example `v0.9.0`). It works for any published release, and running it again for the same tag updates the existing pull request instead of opening a second one.

### The pull request has checks that never start

GitHub does not start other workflows for pull requests opened by GitHub Actions. If `master` requires status checks, close and reopen the pull request to start them.

### "Build Beatnik OS Image" failed with "Tag ... does not match package.json"

The tag was created by hand, or `package.json` was changed after `npm version` ran. Delete the tag as described under [Rules](#rules) and create it again with `npm version`.

### "Build Beatnik OS Image" failed with "Release ... is already published"

Someone pushed a tag, or re-ran a build, for a version that is already published. This is the safeguard working as intended. Use a new version number.
