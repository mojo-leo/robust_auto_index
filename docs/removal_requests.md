# Removal requests

This page explains how a report, or personal data inside a report, can be removed
from the issues, the data files, the git history and the website, and what cannot be
removed. It is written for contributors who want something removed and for the
maintainers who handle the request. It is not legal advice. Background on the risks
is in [Licence and privacy issues](privacy_issues.md).

## Where a report is stored

A report exists in several places, and each needs its own removal step:

| Place | Who can remove it | Removal is complete? |
| --- | --- | --- |
| GitHub issue body and comments | Submitter (edit), maintainers (edit, hide, delete) | Only by deleting the issue or comment: edits keep a public edit history |
| Current YAML file in `autos/` | Maintainers, with a normal commit | Yes for the current version |
| Git history (older commits) | Maintainers, by rewriting history and force pushing | Only in this repository, not in clones and forks |
| GitHub cached views and pull request refs | GitHub Support | Yes, after GitHub purges them |
| Forks and local clones | Their owners | Only if each owner cooperates |
| Website (GitHub Pages) | Maintainers, by rebuilding the site | Yes, after the next build |
| Copies outside GitHub (search engines, Internet Archive, GH Archive, Software Heritage, reusers) | Each operator or reuser | Only on request to each of them |

## How to request a removal

Send the request without repeating the personal data. Give the issue number, the
car (brand, model) and the reason, for example "issue 42, the description contains my
licence plate".

- For a report that contains no personal data, opening a new issue with the title
  `Removal request: issue 42` is fine.
- For personal data (licence plate, VIN, name, address, phone, e-mail), a public
  issue draws attention to the data. Contact the maintainers privately instead. The
  maintainers should publish a private contact address in the README for this
  purpose.

Anyone affected may ask, not only the submitter: for example the current owner of a
car whose plate is visible in a photo, or a mechanic named in a description. A
request to erase personal data under the GDPR (Article 17) is answered within one
month (Article 12(3)), and it does not depend on the licence.

## Two kinds of removal

The maintainers choose between two levels of removal, depending on what the report
contains.

| Situation | Removal level | Force push? |
| --- | --- | --- |
| The submitter changed their mind, the report contains no personal data | Level 1: remove from the current files | No |
| Duplicate, fake or off-topic report | Level 1 | No |
| Description names a business with accusations | Level 1, and redact the text | Usually no |
| Licence plate, VIN, name, address, phone or e-mail was merged into the YAML file | Level 2: rewrite the history | Yes |
| GDPR erasure request for personal data that is in the history | Level 2 | Yes |

The rule: rewrite the history only when personal data reached a commit. A report
without personal data was licensed under CC BY-SA 4.0, and the licence cannot be
withdrawn (see [Irrevocability](privacy_issues.md#irrevocability)). Removing it
from the current files and the website honours the request, and the old commits
contain nothing that identifies a person.

## Level 1: remove from the current files

1. Delete the entry from the YAML file in `autos/`, or redact the sensitive words in
   the `description`.
2. Commit with a neutral message that does not repeat the data, for example
   `Remove report from issue 42 on request`.
3. Push to `main`. The pages workflow validates the data and rebuilds the website.
4. Handle the issue: close it with the label `removed`, lock it, and delete it if
   the submitter asks or if it contains personal data. Only repository admins can
   delete an issue. Deleting an issue also deletes its edit history.

The entry stays in older commits. Anyone can still find it with `git log -p`.

## Level 2: rewrite the history and force push

A history rewrite replaces every commit that contains the data with a new commit
without it. All later commits get new hashes. The rewritten history must then be
force pushed to GitHub, because it no longer matches the old one.

### Before starting

- Do level 1 first, so that the current files are already clean.
- Warn other maintainers: their local clones and open pull requests will no longer
  match `main`. Merge or close open pull requests first if possible.
- Allow force pushes on `main` temporarily if branch protection blocks them.
- Install [git filter-repo](https://github.com/newren/git-filter-repo), the tool
  recommended by GitHub. Version 2.47 or later has the option
  `--sensitive-data-removal`.

### Steps

1. Write the strings to remove into a file outside the repository, one per line.
   Each line is replaced by `***REMOVED***` in every file of every commit. Use the
   form `regex:` for patterns, and `==>` to choose the replacement:

   ```text
   VF1RFB00X12345678
   B AB 1234==>[plate removed]
   regex:Garage Muster(mann)?==>[garage]
   ```

2. Rewrite a fresh clone, not your working copy:

   ```bash
   git clone https://github.com/mojo-leo/robust_auto_index.git cleanup
   cd cleanup
   git filter-repo --sensitive-data-removal --replace-text ../expressions.txt
   ```

   To remove a whole file instead (for example a photo committed by mistake), use
   `--invert-paths --path path/to/file`.

3. Check that the strings are gone from all commits. This must print nothing:

   ```bash
   git log --all -p | grep -F "VF1RFB00X12345678"
   ```

4. Force push all branches and tags:

   ```bash
   git remote add origin https://github.com/mojo-leo/robust_auto_index.git
   git push --force --mirror origin
   ```

   GitHub rejects updates to the read-only `refs/pull/*` refs. These errors are
   expected; GitHub Support cleans them up in the next step.

5. Contact GitHub Support through their sensitive data removal form. Give the
   repository, the affected pull requests if any, and the first changed commits that
   `git filter-repo` printed. GitHub then removes cached views of the old commits
   and the references from pull requests. Without this step, the old commits stay
   reachable on GitHub by their hash.
6. Delete `expressions.txt` (it contains the data) and the `cleanup` clone.
7. Ask other maintainers and contributors to delete their old clones and clone the
   repository again. A `git pull` on an old clone would merge the old history back
   in, and a later push would publish the data again.
8. Check the forks (`gh api repos/mojo-leo/robust_auto_index/forks`). Forks keep the
   old history. Ask each fork owner to delete the fork or rewrite it. GitHub can
   help only if the owner does not cooperate and the data falls under its policies.
9. Re-enable branch protection and check that the website was rebuilt.

### Costs and limits of a force push

- All commit hashes after the first changed commit change. Links to old commits,
  tags and pull requests break.
- Every clone made before the rewrite still contains the data. The force push
  cannot reach them.
- The more often history is rewritten, the more work it creates for every
  contributor. This is why it is reserved for personal data, and why reports are
  reviewed before they are merged.
- Several requests can be combined into one rewrite if none of them is urgent.
  A licence plate or VIN is urgent: rewrite at once.

## Copies outside GitHub

Removal from the repository does not reach copies made by others. Contributors who
want those removed, or maintainers acting for them, can ask:

- search engines, through their removal tools for outdated content, or a request to
  delist under the GDPR;
- the Internet Archive, through its removal request contact;
- Software Heritage and GH Archive, through their takedown procedures;
- reusers of the data. The licence does not oblige them to delete a report, but the
  GDPR applies to them independently when the data is personal.

## Keeping a record

Maintainers keep a short log of requests: date of the request, issue number, level
of removal, date completed. The log must not contain the removed data. It shows that
requests were handled, and it helps to spot repeated problems, for example a form
field that invites personal data.

## Reducing the need for removals

Most level 2 removals can be avoided before the merge:

- Never merge an issue that is labelled `privacy-check` until a maintainer has
  reviewed it.
- Copy only the fields of the form into the YAML file, never comments or images.
- Redact names of businesses and people in descriptions during the import.
- Delete and re-create an issue that contained personal data before importing it
  (see
  [Edit history and what maintainers do](privacy_issues.md#edit-history-and-what-maintainers-do)).
