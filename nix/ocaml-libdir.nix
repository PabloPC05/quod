{
  runCommand,
  writeShellScriptBin,
  ocamlPackages,
}:

# `clerk` compila y enlaza los tests del backend OCaml asumiendo un switch
# estilo opam: busca las librerías requeridas en `$(ocamlc -where)/<lib>`
# (ver build_system/clerk_backend/ocaml.ml). nixpkgs instala las librerías
# OCaml en `lib/ocaml/<versión>/site-lib`, así que se compone un directorio
# de librerías con enlaces a la stdlib del compilador y a `zarith`, y se
# envuelve `ocamlc` para que `-where` apunte a él.
let
  ocaml = ocamlPackages.ocaml;
  zarith = ocamlPackages.zarith;

  libdir = runCommand "catala-ocaml-libdir" { } ''
    mkdir -p $out/lib/ocaml
    cp -rs ${ocaml}/lib/ocaml/. $out/lib/ocaml/
    find $out -type d -exec chmod u+w {} +
    ln -s ${zarith}/lib/ocaml/*/site-lib/zarith $out/lib/ocaml/zarith
    cp -rs ${zarith}/lib/ocaml/*/site-lib/stublibs/. $out/lib/ocaml/stublibs/
  '';
in
writeShellScriptBin "ocamlc" ''
  if [ "$#" -eq 1 ] && [ "$1" = "-where" ]; then
    echo ${libdir}/lib/ocaml
  else
    exec ${ocaml}/bin/ocamlc "$@"
  fi
''
// {
  meta = {
    description = "Directorio de librerías OCaml de clerk con zarith enlazado";
    inherit (ocaml.meta) platforms;
    maintainers = [ ];
  };
}
