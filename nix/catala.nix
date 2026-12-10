{
  lib,
  fetchFromGitHub,
  fetchurl,
  ocamlPackages,
  ninja,
  version ? "1.3.2",
}:

# Catala 1.x no está empaquetado en nixpkgs: se compila desde la fuente oficial
# fijando versión (tag) y hash del árbol, con las dependencias OCaml de nixpkgs.
# El paquete instala los binarios `catala`, `clerk` y `catala_legifrance`, más
# las librerías runtime de los backends (ocaml, python, c, java, jsoo).
let
  # Catala 1.3.2 usa `Yojson.Safe.t` con las etiquetas `Tuple` y `Variant`, que
  # yojson 3.x ha eliminado (`compiler/shared_ast/encoding.ml`). Se fija la
  # rama 2.x disponible en nixpkgs en lugar de parchear la fuente.
  ocamlPackages' = ocamlPackages.overrideScope (
    final: prev: {
      yojson = ocamlPackages.yojson.overrideAttrs (_: {
        version = "2.2.2";
        src = fetchurl {
          url = "https://github.com/ocaml-community/yojson/releases/download/2.2.2/yojson-2.2.2.tbz";
          hash = "sha256-mr+tjJp51HI60vZEjmacHmjb/IfMVKG3wGSwyQkSxZU=";
        };
      });
    }
  );
in
ocamlPackages'.buildDunePackage {
  pname = "catala";
  inherit version;

  src = fetchFromGitHub {
    owner = "CatalaLang";
    repo = "catala";
    tag = version;
    hash = "sha256-LKtAuorcSWdzyBIuiIofEjU7ft+hn6JAEki+N9yFzfo=";
  };

  # `clerk` genera ficheros build.ninja (ninja_utils) y los ejecuta al compilar
  # los backends: necesita el binario `ninja` en tiempo de build. Las reglas de
  # dune invocan además `menhir` (parser), `cppo` (lexers), `ocaml-crunch`
  # (assets embebidos) y el binario `cmdliner` (páginas man y autocompletado).
  nativeBuildInputs = with ocamlPackages'; [
    cmdliner
    cppo
    crunch
    menhir
    ninja
  ];

  buildInputs = with ocamlPackages'; [
    alcotest
    bindlib
    cmdliner
    crunch
    cppo
    hex
    json-data-encoding
    menhir
    menhirLib
    ninja_utils
    ocamlgraph
    ocolor
    otoml
    re
    sedlex
    ubase
    uucp
    yojson
    zarith
  ];

  # `clerk` localiza el stdlib, los runtimes de backend y los plugins de forma
  # relativa al ejecutable (`$out/lib/catala/...`). nixpkgs separa las librerías
  # OCaml en la salida `dev`, así que se empaqueta todo junto y se expone el
  # enlace que clerk espera, sin duplicar ficheros.
  outputs = [ "out" ];

  postInstall = ''
    ln -s "$(cd $out/lib && echo ocaml/*/site-lib/catala)" $out/lib/catala
  '';

  # El compilador imprime esta versión en `catala --version` / `clerk --version`.
  env.CATALA_VERSION = version;

  meta = {
    description = "Compiler and library for the Catala literate programming language for tax code specification";
    homepage = "https://catala-lang.org";
    license = lib.licenses.asl20;
    mainProgram = "clerk";
    platforms = lib.platforms.unix;
  };
}
