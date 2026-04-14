# permissions-lib (`permissions_lib.permissions`)

This file has some small functions that check **who is allowed to see or change tasks**.

Your app should have a `User` (with `id` and `role`) and a `Task` (with `user_id`). You call these helpers from your routes after login, for example with Flask-Login and `current_user`.

## `is_admin(user)`

Checks if the user is an admin. It returns `True` only if the user exists and `role` is the string `"admin"`.

We use `getattr` for `role` so the code does not crash if `role` is missing. If there is no role, we treat them like a normal user, not an admin.

Admins can skip the “only my tasks” rule and see tasks from everyone.

## `user_id(user)` and `task_owner_id(task)`

These return `user.id` and `task.user_id` with `getattr`. If something is missing, you get `None` instead of an error.

I use them so we can write simple checks like “does this task belong to this user?” in one place.

## `can_view_task(user, task)`

Use this when you have **one** task (for example one row from the database) and you want to know if this user can open it or edit it.

- No user or no task → `False`.
- Admin → `True`.
- Normal user → `True` only if the task’s `user_id` is the same as the user’s `id`.

So: normal users only their own tasks. Admins can view any task.

## `can_edit_task(user, task)` and `can_delete_task(user, task)`

Both just use `can_view_task`. So if you can view the task, you can edit and delete it too (owner or admin).

## `can_view_analytics(user)`

Returns `True` if there is a logged-in user (if `user` is not empty/false). So right now **anyone who is logged in** can see analytics. You can change this later if you want only admins or another role.

## `task_scope_query(user, task_model)`

`can_view_task` checks **one** task object. For a **list page** or API that returns many tasks, you need a database query that already filters by user. You should not load all tasks and then filter in Python.

You pass the logged-in user and the model class (like `Task`). It needs to work with Flask-SQLAlchemy (`.query` on the model).

- Admin → you get `Task.query` with no filter, so they see all tasks.
- Normal user → you get only rows where `user_id` matches that user.

So the list page follows the same rules as viewing one task.

Example:

`tasks = task_scope_query(current_user, Task).order_by(Task.created_at.desc()).all()`
