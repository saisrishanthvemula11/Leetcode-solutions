# Automatic LeetCode organization

Connect your LeetHub extension to `saisrishanthvemula11/Leetcode-solutions` and enable automatic upload. When the extension pushes an accepted solution to `main`, the `Organize LeetCode solutions` GitHub Actions workflow creates or updates:

- `LEETCODE_HISTORY.md` — a searchable list of saved problems, earliest Git save date and latest code change date (IST), topic tags, direct problem links where known, and solution links.
- `LEETCODE_INDEX.md` inside each matching topic folder (e.g. `Arrays`, `Sliding_Window`, `prefix_sum`, `hash_maps`). Open it to find the original solution. A problem with multiple tags appears in multiple indexes but its code is not copied or moved.

Existing manually organized code remains untouched. Exact normalized manual names and synced slugs are grouped when possible, with links to all existing files. Manual titles are not used to guess external problem links. Cases that cannot be matched confidently may remain separate. Other tags are still listed in the history.

For full automatic categorization, the organizer checks the problem README, LeetHub v2's topic index, and (as a fallback) LeetCode's public question metadata endpoint. It never needs your LeetCode password or a separate API token. If the public endpoint is unavailable, the problem appears in the history with unknown topics until a later run obtains metadata. Successful public lookups are cached. A maximum of 20 lookups per run and a stop on access/network errors limit external requests.

The timeline shows Git save/change dates, **not verified submission dates**. LeetHub may skip identical resubmissions, so they do not add history entries. For older problems uploaded later, the save date can be different from when you solved them. Historical LeetCode submissions not present in the repository are not imported by this workflow.

You can also run the organizer manually in GitHub: **Actions → Organize LeetCode solutions → Run workflow**. No separate server is required. GitHub Actions must be enabled and the workflow must be permitted to write repository contents. The script only writes generated indexes and its metadata cache, never your source code. If you want to stop it, disable this workflow in Actions.
