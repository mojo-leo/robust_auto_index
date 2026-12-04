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
| Old commits reachable by hash, and pull request refs | GitHub Support, on request | Not guaranteed: Support decides whether the data qualifies (see below) |
| Forks and local clones | Their owners | Only if each owner cooperates; GitHub does not clean forks |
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
   expected: only GitHub can act on those refs.

5. Open a ticket in the [GitHub Support portal](https://support.github.com/) and
   ask for the old commits to be removed. GitHub's guide asks for:

   - the repository (`mojo-leo/robust_auto_index`);
   - the number of affected pull requests, counted in the rewritten clone with
     `grep -c '^refs/pull/.*/head$' .git/filter-repo/changed-refs`;
   - the "First Changed Commit(s)" printed by `git filter-repo`;
   - the general type of data and why the commits must be removed.

   Do not put the data itself (the plate, the VIN, the name) in the ticket. GitHub
   decides whether to help: see
   [What a force push leaves on GitHub](#what-a-force-push-leaves-on-github).
6. Delete `expressions.txt` (it contains the data) and the `cleanup` clone.
7. Ask other maintainers and contributors to delete their old clones and clone the
   repository again. A `git pull` on an old clone would merge the old history back
   in, and a later push would publish the data again.
8. Check the forks (`gh api repos/mojo-leo/robust_auto_index/forks`). Forks keep the
   old history. Ask each fork owner to delete the fork or rewrite it, for example
   with an issue in the fork or a comment that does not repeat the data. GitHub does
   not give out the contact details of fork owners. This step is also part of the
   duty to inform under
   [Article 17(2)](#informing-others-who-copied-the-data-gdpr-article-172).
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

### What a force push leaves on GitHub

A force push changes what the branches point to. It does not delete the old commits
from GitHub. GitHub's guide
[Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
says that after a rewrite and force push, the commits with the data may still be
accessible:

- in any clones or forks of the repository;
- directly by their commit hashes, in cached views on GitHub;
- through any pull requests that reference them.

On forks, the guide says that a commit that exists in a fork "will continue to be
accessible there", and that the repository owner must ask the fork owners to remove
the data or delete the fork.

GitHub Support is the only way to deal with the cached views and the pull request
refs, but its help is not guaranteed. The guide is written for secrets such as
passwords and tokens. It states that Support "won't remove non-sensitive data" and
helps only where the risk "can't be mitigated by rotating affected credentials". A
licence plate or a VIN cannot be rotated, but the guide does not say whether Support
treats it as sensitive. The guide also does not describe what Support does after the
ticket: it only promises "further guidance on the remaining steps".

Two other GitHub channels exist, and neither is a sure fit:

- The
  [Private Information Removal Policy](https://docs.github.com/en/site-policy/content-removal-policies/github-private-information-removal-policy)
  covers information that should have been kept confidential and whose publication
  poses a security risk, with government identification numbers as an example for
  individuals. It does not mention names, addresses, plates or VINs. GitHub does not
  disable forks automatically under this policy: the request must list them. The
  form is at <https://support.github.com/contact/private-information>.
- The
  [GitHub General Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)
  gives data subjects a right to erasure of their personal data, requested by e-mail
  to privacy@github.com. A person whose plate or VIN is in the repository can use it
  directly.

Conclusion: a force push alone does not erase data from GitHub. The full procedure
(force push, Support ticket, fork owners contacted) can remove most of it from
GitHub, but the result depends on GitHub's decision and on the fork owners, and it
never reaches clones made before the rewrite. Compliance with the GDPR comes from
handling each request properly and documenting it, not from a promise that
committed data can always be erased. Keeping personal data out of commits remains
the only reliable protection.

## Informing others who copied the data (GDPR Article 17(2))

Removing the data from this repository is not the end of the maintainers' duty.
Article 17(2) of the GDPR applies to a controller that made the data public:

> Where the controller has made the personal data public and is obliged pursuant to
> paragraph 1 to erase the personal data, the controller, taking account of available
> technology and the cost of implementation, shall take reasonable steps, including
> technical measures, to inform controllers which are processing the personal data
> that the data subject has requested the erasure by such controllers of any links
> to, or copy or replication of, those personal data.

Publishing reports in a public repository and on a website makes them public, so
this duty applies when an erasure request concerns personal data. It is a duty to
inform with reasonable effort, not a duty to succeed. Reasonable steps for this
project:

- Fork owners: list the forks (step 8 above) and tell each owner, without repeating
  the data, that an erasure request concerns commits in their fork and which commits
  or file are affected.
- Search engines: request removal of outdated content from the cached results, or
  ask the data subject to request delisting.
- The Internet Archive: send a removal request for the archived pages of the issue
  and the website.
- Software Heritage and GH Archive: use their takedown procedures.
- Known reusers of the dataset: inform them of the request. The licence does not
  oblige them to delete a report, but the GDPR applies to them independently when
  the data is personal.

Record in the request log whom you informed and when. Copies the maintainers do not
know about, such as private clones, cannot be reached, and Article 17(2) does not
require it.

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

## Sources

Checked on 4 December 2026:

- GitHub Docs,
  [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository).
- GitHub Docs,
  [GitHub Private Information Removal Policy](https://docs.github.com/en/site-policy/content-removal-policies/github-private-information-removal-policy).
- GitHub Docs,
  [GitHub General Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).
- GDPR, [Article 17](https://gdpr-info.eu/art-17-gdpr/), right to erasure.
