export function Logo({ negativo = false, altura = 44 }: { negativo?: boolean; altura?: number }) {
  return (
    <img src={negativo ? "/img/fama_horizontal_negativa.svg" : "/img/fama_horizontal_positiva.svg"}
      alt="Fama Turismo" height={altura} style={{ height: altura, width: "auto", display: "block" }} />
  );
}
