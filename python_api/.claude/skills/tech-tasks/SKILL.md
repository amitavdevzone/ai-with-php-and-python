---
name: tech-tasks
description: Use when the user asks to "sequence tasks", "create tech tasks", "add implementation order", or "break down the spec into tasks" for a Laravel spec document. Analyses the spec from a Laravel expert's perspective and produces a dependency-ordered task table.
---

# Tech Tasks

Analyse a spec document and produce an ordered implementation task sequence where each task can begin without waiting for a later one.

## Process

1. **Read the spec** — understand all components: models, migrations, enums, DTOs, services, jobs, commands, tests, and any frontend pages.
2. **Identify all tasks** — one task per discrete file or artefact to create or modify.
3. **Map dependencies** — determine what each task requires to exist before it can start.
4. **Order by dependency** — sort so no task appears before its dependencies. Tasks with no dependencies come first.
5. **Insert the table** — add a `## Implementation Task Sequence` section to the spec file, immediately after the `## Context` section and before the next `---` divider.

## Dependency Rules (Laravel)

Apply these rules when ordering:

| Task type | Must come after |
|-----------|----------------|
| Migration | Nothing — migrations have no code deps |
| Enum | Nothing — pure PHP, no deps |
| Spatie Data object / DTO | Nothing — pure PHP, no deps |
| Model | Its migration + any enums used in `casts()` |
| Factory | Its model |
| Service / Action | Any DTOs it returns or accepts; any models it queries |
| Scoring / Domain class | Any DTOs it returns |
| Artisan command | All services, models, and domain classes it calls |
| Unit tests | The class under test |
| Feature tests | The command/controller under test + relevant factories |
| Controller | Its form requests, models, and any policies |
| Form Request | Nothing — no deps beyond framework |
| Policy | Its model |
| Job | Any services, models, DTOs it uses |
| Seeder | Its factory |

## Output Format

Add this table to the spec after `## Context`:

```markdown
## Implementation Task Sequence

Tasks ordered so each can be completed without blocking on a later task.

| # | Task | File | Depends On | Done |
|---|------|------|------------|------|
| 1 | Create `SomeEnum` enum | `app/Enums/SomeEnum.php` | — | |
| 2 | Create migration `create_things_table` | `database/migrations/` | — | |
| 3 | Create `ThingData` Spatie Data object | `app/Data/ThingData.php` | — | |
| 4 | Create `Thing` model | `app/Models/Thing.php` | #1, #2 | |
| 5 | Create `Thing` factory | `database/factories/ThingFactory.php` | #4 | |
| 6 | Create `ThingService` | `app/Services/ThingService.php` | #3, #4 | |
| 7 | Create `DoThingCommand` | `app/Console/Commands/DoThingCommand.php` | #6 | |
| 8 | Write unit tests for `ThingService` | `tests/Unit/ThingServiceTest.php` | #6 | |
| 9 | Write feature tests for `DoThingCommand` | `tests/Feature/DoThingCommandTest.php` | #5, #7 | |
```

Use `—` in the Depends On column when a task has no dependencies.

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Listing model before its migration | Migration always precedes model |
| Listing factory before model | Factory depends on the model class |
| Listing feature tests before factory | Tests use factories — factory must exist first |
| Listing service before its DTOs | Service returns/accepts DTOs — DTOs come first |
| Listing command before its service | Command orchestrates the service — service first |
| Grouping all tests at the end | Unit tests can go immediately after the class they test; only feature tests need factories |
| Forgetting enums used in model casts | Enum must be created before the model that casts to it |
