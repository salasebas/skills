# Writing for a maintainer

The reader is the maintainer. They know the code better than you and read many of these a day. Write the shortest text that lets them decide.

Use ASD-STE100 Simplified Technical English: short sentences, one idea in each sentence, active voice, common words, and one word for one thing.

## Before you write

- Read the repository's CONTRIBUTING file and its issue or PR template. Answer each field the template asks for in a sentence or two.
- If the project bans AI-written contributions or asks contributors to disclose AI use, tell the user before anything is posted. Keep an AI-use note the text already has as the author wrote it.
- Follow the title convention of recently merged PRs. Name the effect the reader cares about.

## What each text carries

- **PR description**: what was wrong, shown with one example, and what the change does, in one sentence. Then each change in behavior and each of the maintainer's tests you had to change, because those need their decision. How the code does it is in the diff.
- **Issue**: the smallest input that shows the problem, what happens, what you expected, and the version. One question at most.
- **Comment that asks something**: the fact that prompted it and the question, in one or two sentences.
- **Security report**: the rule the code breaks, with its spec section; where, as file and function; the impact, with one number; and the fix you suggest. Offer the repro and the full measurements instead of including them.

## Examples

A PR to kushaldas/bergshamra. The first draft:

> With uppsala 0.12.1, C14N keeps a literal tab, line feed, or carriage return in an attribute value, and a carriage return in CDATA. XML 1.0 says a parser must read the first as a space (§3.3.3) and the second as a line feed (§2.11). So Bergshamra digests different bytes than a conforming signer. It rejects that signer's valid signatures, and other verifiers reject the signatures Bergshamra makes over such documents. uppsala 0.12.2 applies both rules, so this PR raises the workspace requirement to 0.12.2. The new test in bergshamra-c14n fails on 0.12.1 and passes on 0.12.2.
>
> uppsala 0.12.2 also rejects `xmlns:p=""`, which Namespaces in XML 1.0 §3 forbids. Because of that, `prefixed_undeclaration_then_rebinding_does_not_re_emit_declaration` can no longer parse its input. I replaced it with a test that checks the parser rejects that input. Tell me if you would rather keep the old test another way.
>
> I found this through saml-rs, which reads the document with a second, conforming parser. With 0.12.1, a signed `&#x9;` that someone changes to a literal tab still verifies there, while saml-rs reads a space. Bergshamra alone reads both sides with uppsala, so on its own it only sees the rejected signatures.
>
> `cargo test --workspace --lib` passes with the default, RustCrypto, and AWS-LC features, and clippy is clean. I did not run the xmlsec interop scripts.

What the user posted:

> uppsala 0.12.1 doesn't normalize whitespace as XML 1.0 requires (§3.3.3, §2.11), so valid signatures fail with a digest mismatch:
>
> ```
> input                    0.12.1           expected
> <a x="p\tq"/>            x="p&#x9;q"      x="p q"
> <a x="p\r\nq"/>          x="p&#xD;&#xA;q" x="p q"
> <![CDATA[p\r\nq]]>       p&#xD;\nq        p\nq
> <![CDATA[p\rq]]>         p&#xD;q          p\nq
> ```
>
> 0.12.2 fixes it, so this bumps the requirement and adds a test.
>
> 0.12.2 also rejects `xmlns:p=""` (Namespaces 1.0 §3), so I changed `prefixed_undeclaration_then_rebinding_does_not_re_emit_declaration` to check that rejection.

A PR to jakubkrehel/outtrue. The first draft:

> The class rules read `className` only. Solid, Preact and Qwik put classes in `class`, so `<Button class="mt-[16px]">` passed every rule. Now `isClassAttribute` matches `class` too, and every rule that goes through it reads both. React warns on `class`, so React code sees no change.
>
> `layout-only-classname` and `no-template-classname` now name the attribute that the file uses in their messages. `classname-passthrough` also follows a destructured `class` prop. It reports each unused prop on its own, because a Preact component can take both.
>
> A new test runs `no-raw-values`, `semantic-tokens-only` and `layout-only-classname` on a Solid, a Preact and a Qwik fixture. With `class`, each fixture gets the same reports as with `className`. The new tests fail on main, and the full suite passes under Oxlint and ESLint. Solid's `classList` is left for a second PR.

What the user posted:

> The class rules only read `className`. Solid, Preact and Qwik put classes in `class`, so the rules never saw them there. Now `isClassAttribute` matches `class` too, and every rule that goes through it reads both. React warns on `class`, so React code sees no change.
