export function Logo({ negativo = false, altura = 44 }: { negativo?: boolean; altura?: number }) {
  return (
    <img src={negativo ? "/img/fama_horizontal_negativa.svg" : "/img/fama_horizontal_positiva.svg"}
      alt="Fama Turismo" height={altura} width={Math.round(altura * 2.077)} style={{ height: altura, width: "auto", display: "block" }} />
  );
}
