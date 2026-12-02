import enum
from app.models.user import ROle



class Permission(str, enum.Enum):
    USERS_READ = "users:read"
    USERS_MANAGE = "users:manage"
    ROLES_ASSIGN = "roles:assign"
    USERS_DELETE = "users:delete"

ROLE_PERMISSIONS: dict[ROle, set[Permission]] = {
    ROle.USER: set(),
    ROle.ADMIN: {
        Permission.USERS_READ,
        Permission.USERS_MANAGE,
    },
    ROle.SUPERADMIN: {
        Permission.USERS_READ,
        Permission.USERS_MANAGE,
        Permission.ROLES_ASSIGN,
        Permission.USERS_DELETE,
    },
}