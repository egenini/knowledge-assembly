---
id: RF-006
title: Work with nested projects
status: proposed
source: C-041, C-051
related: [RF-001, RF-002, RF-003, RF-005]
---

# RF-006 · Work with nested projects

## Need

As a person with a product made of modules or a suite made of add-ins, I want each part to keep its own questions and see the decisions of the parts that contain it so that a decision of the whole holds for every part without copying it.

## Behavior

1. A project is a folder with a questions folder; its parent is the nearest folder above whose questions folder has a MAP.md or a PROJECT.md.
2. Each project has a key, declared with `project --key KEY` in PROJECT.md, of lowercase letters, digits and hyphens; while it is not declared, the name of the folder is used. `project` shows the key, the parent, the contained projects, the folders not searched and the store.
3. The path of a project joins the keys from the top project; a question of another project is referenced as `path/C-NNN`.
4. A question depends only on questions of its project or of the projects that contain it.
5. `--project` selects the project to work on by its path from the top, its path from the current project or its key when only one project has it.
6. The check warns about a key with other characters, about a project inside another or containing others with its key undeclared, and about two contained projects with the same key; `project --key` rejects a key with other characters.

## Rules

- The search for contained projects does not enter a contained project, the folders that start with a dot, nor, by default, node_modules, __pycache__, venv, env, bin, obj, target, dist, build and out (C-051).
- The `skip` field of the header of PROJECT.md, an inline list, adds folder names to the ones skipped, and `!name` searches a folder of the list or one that starts with a dot anyway. Each project rules its own search; `project --key` keeps the field.

## Acceptance criteria

### Parent and undeclared key

Given product has questions with a MAP.md and module-a, inside it, has its own
When project runs in module-a
Then it says module-a is contained in product and warns that its key is undeclared

### Declare the key

Given the project above
When project --key mod-a runs in module-a
Then the key is mod-a, the path product/mod-a and PROJECT.md exists

### Invalid key

Given the project above
When project --key "Mod A" runs
Then it stops with an error

### Dependency on a containing project

Given C-001 of mod-a depends on product/C-001
When check and context C-001 run in mod-a
Then check finds no warning, and context shows product/C-001 among its dependencies and product/C-002, also decided, among the decisions of the containing projects

### Overview at the top

Given the last question worked on is C-001 of mod-a
When overview runs in product
Then it shows product/mod-a/C-001 as the last one worked on and a line for product/mod-a

### Select a project

Given the projects above
When --project mod-a context C-001 runs in product
Then it shows the question of mod-a

### Dependency outside

Given C-001 of mod-b, sibling of mod-a, depends on product/mod-a/C-001
When check runs in mod-b, and check --all in product
Then both warn about it, and check --all names the project product/mod-b

### Folders skipped by default

Given suite has contained projects in addin-a, tools/addin-d, build/addin-b and .docs/addin-c, and no skip field
When project runs in suite
Then it contains suite/addin-a and suite/addin-d, and says which folders are not searched

### The skip field

Given the PROJECT.md of suite has skip: [tools, '!build', '!.docs']
When project runs in suite
Then it contains addin-a, addin-b and addin-c and not addin-d, says "folders that start with a dot (except .docs)" and lists tools and not build; declaring the key again keeps the field

### Duplicate key

Given module-c also declares the key mod-a
When project runs in product
Then it warns that two contained projects use the key mod-a

## Scope

- Out of scope: moving a question between projects; the skill describes the steps.
