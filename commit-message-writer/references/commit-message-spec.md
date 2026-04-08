# Commit Message Spec Summary
This reference summarizes the parts that matter for drafting commit messages from staged diffs.

## Format

```text
<type>(<scope>): <subject>

<body>

<footer>
```

- `Header` is required.
- `Body` and `Footer` are optional.
- Each line should stay within about 72 characters.

## Allowed Types

- `feat`: new feature
- `fix`: bug fix
- `docs`: documentation only
- `style`: formatting only, no runtime change
- `refactor`: code change that is neither a feature nor a fix
- `test`: add or update tests
- `chore`: build process or auxiliary tool changes

## Subject Rules

- Short description of the purpose of the commit
- Prefer no more than 50 characters
- Start with a verb in present tense
- First letter lowercase
- No trailing period

## Body Rules

- Explain motivation
- Explain what changed compared with previous behavior
- Use present tense
- Multiple paragraphs are allowed

## Footer Rules

Use footer only when needed:

- Breaking change:

```text
BREAKING CHANGE: <description>
```

- Close issues:

```text
Closes #123
Closes #123, #245
```

## Revert Format

For reverting an earlier commit:

```text
revert: feat(scope): subject

This reverts commit <hash>.
```

The body line above is fixed-form and should not be rewritten.
