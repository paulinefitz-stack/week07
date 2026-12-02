# Week 7 - Bugs found by checking and testing

## Bug 1 (Lab 2)
- **Found by:** pytest (a test written from the spec)
- **Where:** validators.py, is_valid_title
- **What the specification says should happen:** a title of 200 characters is allowed
- **What actually happened:** a 200-character title was rejected (returned False)
- **How I fixed it:** changed < to <= so 200 counts as valid
- **The test or rule that now catches it:** test_title_of_200_characters_is_valid in test_from_spec.py

## Bug 2 (Lab 1)
- **Found by:** Ruff (linter) in Lab 1: F841, F821 and E722
- **Where:** average_score, lines 20–22
- **What the specification says should happen:** return the average of the scores, or 0 if the list is empty
- **What actually happened:** the typo `totl` caused a NameError, but the bare `except:` caught it and returned 0, so the function returned 0 for every list without any error
- **How I fixed it:** corrected `totl` to `total` and changed `except:` to `except ZeroDivisionError:` so only an empty list returns 0
- **The test or rule that now catches it:** Ruff rules F821 (undefined name) and E722 (bare except)

## Bug 3 (Lab 1)
- **Found by:** Ruff (linter) in Lab 1: S608
- **Where:** find_member, line 13
- **What the specification says should happen:** look up a member by name safely
- **What actually happened:** the SQL query was built by putting `name` straight into the query text, so someone could type a name containing SQL code and change what the query does (SQL injection)
- **How I fixed it:** used a parameter instead: `conn.execute("SELECT * FROM members WHERE name = ?", (name,))`, so the name is always treated as data, never as SQL
- **The test or rule that now catches it:** Ruff rule S608 (SQL built from strings)

## Bug 4 (Lab 1)
- **Found by:** Ruff (linter) in Lab 1: B006
- **Where:** add_member, line 6
- **What the specification says should happen:** each new member gets their own tags list containing 'new'
- **What actually happened:** `tags=[]` as a default value creates one list that is shared between every call, so tags built up over time (the second member got ['new', 'new'], and so on)
- **How I fixed it:** changed the default to `tags=None` and added `if tags is None: tags = []` so every call gets a fresh list
- **The test or rule that now catches it:** Ruff rule B006 (mutable default argument)
