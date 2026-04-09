def is_admin(user):
    return user and getattr(user, "role", "") == "admin"


def user_id(user):
    return getattr(user, "id", None)


def task_owner_id(task):
    return getattr(task, "user_id", None)


def can_view_task(user, task):
    if not user or not task:
        return False
    if is_admin(user):
        return True
    return task_owner_id(task) == user_id(user)


def can_edit_task(user, task):
    return can_view_task(user, task)


def can_delete_task(user, task):
    return can_view_task(user, task)


def can_view_analytics(user):
    return bool(user)


def task_scope_query(user, task_model):
    if is_admin(user):
        return task_model.query
    return task_model.query.filter_by(user_id=user_id(user))

