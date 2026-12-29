{
  description = "Quod — motor fiscal en Catala con entorno reproducible";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs =
    { self, nixpkgs }:
    let
      systems = [
        "x86_64-linux"
        "aarch64-linux"
        "aarch64-darwin"
      ];
      forAllSystems =
        f:
        nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system} self.packages.${system});
    in
    {
      packages = forAllSystems (
        pkgs: _: {
          catala = pkgs.callPackage ./nix/catala.nix { };
          # `ocamlc` envuelto para que clerk encuentre zarith (backend OCaml).
          catala-ocamlc = pkgs.callPackage ./nix/ocaml-libdir.nix { };
          default = self.packages.${pkgs.stdenv.hostPlatform.system}.catala;
        }
      );

      devShells = forAllSystems (
        pkgs: packages: {
          default = pkgs.mkShell {
            packages = [
              packages.catala
              # Backends: ocaml (por defecto), python y c.
              pkgs.ocamlPackages.ocaml
              pkgs.ocamlPackages.findlib
              pkgs.ocamlPackages.dune_3
              pkgs.gcc
              # El runtime C de Catala usa GMP (entero/decimal exactos).
              pkgs.gmp
              pkgs.gnumake
              # Backend Python de Catala (lo usa `clerk test --backend python`)
              # más las dependencias del fuzzing de `tests/fuzzing/`.
              (pkgs.python3.withPackages (
                ps: [
                  ps.hypothesis
                  ps.xmlschema
                  ps.pymupdf
                  ps.pytest
                  # `pytest -n auto` en `tests/fuzzing/`: reparte los tests
                  # entre los núcleos (local y paso de CI).
                  ps.pytest-xdist
                  # API local unificada (FastAPI + OpenAPI + cliente de tests).
                  ps.fastapi
                  ps.uvicorn
                  ps.pydantic
                  ps.httpx
                ]
              ))
              pkgs.ninja
              pkgs.git
              pkgs.bashInteractive
            ]
            # `scripts/clerk_slot.sh` usa el binario `flock`, que macOS no trae.
            ++ pkgs.lib.optionals pkgs.stdenv.hostPlatform.isDarwin [ pkgs.flock ];

            shellHook = ''
              # Prioridad al `ocamlc` que expone zarith donde clerk lo busca.
              export PATH=${packages.catala-ocamlc}/bin:$PATH
              # A `stderr`: `stdout` queda limpio para quien envuelve `nix develop --command` (contrato 1.0
              # de quod-pipeline, `B1`).
              echo "Quod devShell · Catala $(clerk --version 2>/dev/null || echo 'no disponible')" >&2
            '';
          };
        }
      );

      formatter = forAllSystems (pkgs: _: pkgs.nixfmt);
    };
}
