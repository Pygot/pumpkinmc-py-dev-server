import componentize_py
import tempfile
import os


def _build_entrypoint_wrapper(app_module: str, wrapper_dir: str) -> str:
    wrapper_name = "_pumpkin_componentize_entry"
    wrapper_path = os.path.join(wrapper_dir, f"{wrapper_name}.py")

    with open(wrapper_path, "w", encoding="utf-8") as wrapper_file:
        wrapper_file.write(
            "from pathlib import Path\n"
            "from pumpkin_api.impl import MetadataImpl, WitWorldImpl\n\n"
            "WitWorld = WitWorldImpl\n"
            "Metadata = MetadataImpl\n\n"
            f"import {app_module}\n"
        )
    return wrapper_name


def build(app_module):
    import importlib.util

    pkg_dir = os.path.dirname(importlib.util.find_spec("pumpkin_api").origin)  # type: ignore

    wit_dir = os.path.join(pkg_dir, "..", "..", "wit", "v0.2")  # Be careful of the version number
    if not os.path.exists(wit_dir):
        wit_dir = os.path.join(pkg_dir, "wit")

    pkg_parent_dir = os.path.dirname(pkg_dir)

    print(f"Building {app_module}...")
    print(f"WIT: {os.path.abspath(wit_dir)}")

    with tempfile.TemporaryDirectory(prefix="pumpkin-api-build-") as wrapper_dir:
        wrapper_module = _build_entrypoint_wrapper(
            app_module,
            wrapper_dir,
        )

        componentize_py.componentize(
            wit_path=[wit_dir],
            worlds=[],
            features=[],
            all_features=False,
            bindings_module="wit",
            python_path=[
                os.path.abspath("plugins"),  # original: .
                os.path.abspath(pkg_parent_dir),  # type: ignore
                os.path.abspath(wrapper_dir),
            ],
            module_worlds=[],
            app_name=wrapper_module,
            output_path=f"{os.path.abspath('plugins')}/{app_module}.wasm",  # output_path goes from root
            stub_wasi=False,
            import_interface_names=[],
            export_interface_names=[],
            full_names=False,
            intersect_world=None,
        )