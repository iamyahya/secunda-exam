from .buildings import router as router_building
from .categories import router as router_category
from .companies import router as router_company
from .health import router as router_health

routers = [
    router_health,
    router_company,
    router_building,
    router_category,
]
