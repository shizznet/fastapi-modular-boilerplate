"""
api/router.py

Dynamic router loader for modular architecture.
Scans all subpackages in src/modules and automatically registers
their `routes.py` if it defines a FastAPI `router`.
"""

import importlib
import pkgutil

from fastapi import FastAPI

import modules
from core.logging import logger


def register_module_routers(app: FastAPI, base_package: str = "modules"):
    """
    Dynamically imports `routes.py` from each subpackage in modules/
    and includes them in the FastAPI app.

    :param app: FastAPI app instance
    :param base_package: Root package (default: 'modules')
    """
    discovered, skipped = [], []

    logger.info(f"[Router] Scanning {base_package} for feature modules...")

    for _, module_name, is_pkg in pkgutil.iter_modules(modules.__path__):
        if not is_pkg:
            continue

        full_module_path = f"{base_package}.{module_name}.routes"
        try:
            module = importlib.import_module(full_module_path)
        except ModuleNotFoundError:
            skipped.append(module_name)
            logger.debug(f"[Router] No routes.py in {module_name}")
            continue
        except Exception as exc:
            logger.exception(
                f"[Router] Failed to import routes for {module_name}: {exc}"
            )
            continue

        router = getattr(module, "router", None)
        if router and hasattr(router, "include_router"):
            prefix = f"/{module_name}"  # 🔹 No more /v1 prefix
            app.include_router(router, prefix=prefix)
            discovered.append(module_name)
            logger.debug(f"[Router] Registered module '{module_name}' under {prefix}")
        else:
            skipped.append(module_name)
            logger.debug(f"[Router] {module_name} has no valid router")

    logger.info(f"[Router] {len(discovered)} module routers registered: {discovered}")
    if skipped:
        logger.info(f"[Router] Skipped modules without routers: {skipped}")


def register_routers(app: FastAPI):
    """Entry point called from core/server.py"""
    register_module_routers(app, base_package="modules")
    logger.info("[Router] All module routers registered successfully ✅")
