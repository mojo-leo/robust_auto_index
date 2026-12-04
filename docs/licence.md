# Licence

This project uses two licences: MIT for the software and CC BY-SA 4.0 for the data and
the documentation. This page lists which licence applies where, explains the choice,
and says what reusers must do. It is not legal advice.

## Summary

| Content | Licence | Where the text is |
|---|---|---|
| Software: `scripts/`, `.github/` | MIT | [`LICENSE`](../LICENSE) at the repository root |
| Data: `autos/`, and reports submitted through GitHub issues | CC BY-SA 4.0 | [`autos/LICENSE.md`](../autos/LICENSE.md) |
| Documentation: `docs/`, `README.md` | CC BY-SA 4.0 | <https://creativecommons.org/licenses/by-sa/4.0/> |

## Why two licences

Code and data are different kinds of work, and each licence fits one of them better.

- Software, MIT: a permissive licence maximises reuse of the scripts. Anyone can adapt
  them, also inside proprietary tools, as long as they keep the copyright notice.
- Data, CC BY-SA 4.0: ShareAlike keeps the collected reports, and databases derived
  from them, open. Anyone who builds on the data must publish the result under the
  same licence.
- Database rights: CC BY-SA 4.0 licenses the EU sui generis database right as well as
  copyright. A software licence such as MIT does not mention database rights. The
  Creative Commons FAQ notes that, in the 4.0 licences, sui generis database rights
  are licensed on the same conditions as copyright.
- Wrong tool for the job: Creative Commons itself writes, "We recommend against using
  Creative Commons licenses for software"
  ([CC FAQ](https://creativecommons.org/faq/#can-i-apply-a-creative-commons-license-to-software)).
  The [MIT licence](https://opensource.org/license/mit) in turn is written for
  software, not for data, so it is not used for `autos/`.

[CC BY-SA 4.0 explained](privacy_issues.md#cc-by-sa-40-explained) describes the data
licence in plain language, so this page does not repeat it.

## Precedents

Other projects use the same split: MIT for code, CC BY-SA 4.0 for data, content or
documentation. Each link below leads to a page that states the licences.

| Project | What it is | Code | Data or content | Source |
|---|---|---|---|---|
| Ruby on Rails | Web application framework, with the Rails Guides as its documentation | MIT | CC BY-SA 4.0 (Rails Guides) | [`MIT-LICENSE`](https://github.com/rails/rails/blob/main/MIT-LICENSE) and the guides licence notice, [`_license.html.erb`](https://github.com/rails/rails/blob/main/guides/source/_license.html.erb) |
| Stack Exchange | Question and answer network (Stack Overflow and others), with the open-source Data Explorer for SQL queries on its data | MIT (Data Explorer) | CC BY-SA, version 2.5, 3.0 or 4.0 depending on the date of the contribution | [Stack Exchange licensing](https://stackoverflow.com/help/licensing) and Data Explorer [`License.txt`](https://github.com/StackExchange/StackExchange.DataExplorer/blob/master/License.txt) |
| FrequencyWords | Word frequency lists for many languages, with the generator code | MIT | CC BY-SA 4.0 | [README, "License" section](https://github.com/hermitdave/FrequencyWords) and [`LICENSE`](https://github.com/hermitdave/FrequencyWords/blob/master/LICENSE) |
| SQL Murder Mystery (Knight Lab) | A game that teaches SQL through a murder investigation | MIT | CC BY-SA 4.0 (text and other content) | [README, "Copyright and License" section](https://github.com/NUKnightLab/sql-mysteries) and [`LICENSE`](https://github.com/NUKnightLab/sql-mysteries/blob/master/LICENSE) |

Larger projects use similar splits with a different pair of licences:

| Project | Code | Data or content | Source |
|---|---|---|---|
| CommonMark | BSD 2-clause (test software and tools) | CC BY-SA 4.0 (specification) | [`LICENSE`](https://github.com/commonmark/commonmark-spec/blob/master/LICENSE) |
| Bootstrap | MIT | CC BY 3.0 (documentation) | [README, "Copyright and license" section](https://github.com/twbs/bootstrap#copyright-and-license) |
| tldr-pages | MIT (`scripts/`) | CC BY 4.0 (pages) | [`LICENSE.md`](https://github.com/tldr-pages/tldr/blob/main/LICENSE.md) |
| GitHub Docs | MIT | CC BY 4.0 (documentation and content) | [README, "License" section](https://github.com/github/docs) and [`LICENSE-CODE`](https://github.com/github/docs/blob/main/LICENSE-CODE) |
| MDN Web Docs | CC0 for code examples added on or after 20 August 2010, MIT for older ones | CC BY-SA 2.5 (prose) | [`LICENSE.md`](https://github.com/mdn/content/blob/main/LICENSE.md) |

## Reusing the data

You may copy, share and adapt the data, also commercially. You must:

1. Credit "robust_auto_index contributors" and link to
   <https://github.com/mojo-leo/robust_auto_index>.
2. Link to the licence: <https://creativecommons.org/licenses/by-sa/4.0/>.
3. Indicate whether you changed the data.
4. Release your adapted version under CC BY-SA 4.0 or a compatible licence.

Example:

> Data from robust_auto_index contributors
> (<https://github.com/mojo-leo/robust_auto_index>), licensed under
> [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Filtered to
> diesel engines; values converted to miles.

## Reusing the scripts

You may use, copy, modify and distribute the scripts, also in proprietary tools. You
must keep the MIT copyright notice and the licence text in all copies or substantial
portions of the software. See [`LICENSE`](../LICENSE).

## Contributions

- Code: pull requests are accepted under the MIT licence.
- Data: reports are accepted under CC BY-SA 4.0. The issue form has a checkbox in
  which you confirm this. Do not copy text you do not own.
- Documentation: changes to `docs/` and `README.md` are under CC BY-SA 4.0.

See [Licence and privacy](privacy_issues.md) for what the checkbox means, which data
must never be submitted, and why the licence cannot be withdrawn for copies already
distributed. To remove your own report from this repository, see
[removal requests](removal_requests.md).

## Not legal advice

This page is a plain-language guide and not legal advice. The licence texts prevail.
