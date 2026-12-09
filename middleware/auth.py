class User:
    def __init__(self, user_id: str, role: str = 'member'):
        self.user_id = user_id
        self.role = role

def require_login(req) -> User:
    user = getattr(req, 'user', None)
    if user is None:
        raise PermissionError('authentication required')
    return user
