#!/bin/zsh
# Choix de l'emplacement de sauvegarde iPhone (Finder)
# 1 = sur le Mac (par défaut) ; 2 = sur SAVED pour UNE sauvegarde, puis retour au Mac

SYNC="$HOME/Library/Application Support/MobileSync"
LIEN="$SYNC/Backup"
LOCAL="$SYNC/Backup.local"                       # sauvegardes sur le Mac
IMAGE="/Volumes/SAVED/iOS_Backup.sparsebundle"   # image APFS sur le disque SAVED
EXTERNE="/Volumes/iOS_Backup"                    # volume de l'image une fois montée

# Sécurité : ne jamais toucher un vrai dossier "Backup"
if [[ -e "$LIEN" && ! -L "$LIEN" ]]; then
  echo ""
  echo "  [!] « Backup » est un vrai dossier, pas un lien : rien n'a été modifié."
  echo "      Renommez-le d'abord (ex. Backup.old)."
  exit 1
fi

# Dossier local : réutilise l'ancien dossier de sauvegarde s'il existe
if [[ ! -d "$LOCAL" ]]; then
  if [[ -d "$SYNC/Backup.old" ]]; then
    mv "$SYNC/Backup.old" "$LOCAL"
  else
    mkdir -p "$LOCAL"
  fi
fi

pointer_vers() {
  ln -sfn "$1" "$LIEN" && echo "  [OK] Les sauvegardes iront dans : $1"
}

echo ""
echo "  Où voulez-vous sauvegarder l'iPhone ?"
echo ""
echo "    1 - Sur le Mac (emplacement par défaut)"
echo "    2 - Sur le disque externe SAVED : une seule sauvegarde, puis retour au Mac"
echo ""
read "choix?  Votre choix (1 ou 2) : "

case "$choix" in
  1)
    echo ""
    pointer_vers "$LOCAL"
    echo "  Branchez l'iPhone et lancez la sauvegarde depuis le Finder."
    ;;
  2)
    if [[ ! -d "$EXTERNE" ]]; then
      if [[ ! -d "$IMAGE" ]]; then
        echo ""
        echo "  [ERREUR] Disque SAVED non branché (image introuvable). Rien n'a été modifié."
        exit 1
      fi
      echo "  Montage de l'image iOS_Backup..."
      hdiutil attach -quiet "$IMAGE" || { echo "  [ERREUR] Impossible de monter l'image."; exit 1; }
    fi
    echo ""
    pointer_vers "$EXTERNE"
    echo ""
    echo "  ----------------------------------------------------------------"
    echo "   1. Lancez la sauvegarde depuis le Finder."
    echo "   2. Quand elle est terminée, ÉJECTEZ le volume « iOS_Backup »."
    echo "   Le lien reviendra alors automatiquement sur le Mac."
    echo "   NE FERMEZ PAS cette fenêtre avant."
    echo "  ----------------------------------------------------------------"
    echo ""
    echo "  En attente de l'éjection de iOS_Backup..."
    while [[ -d "$EXTERNE" ]]; do
      sleep 3
    done
    echo ""
    echo "  iOS_Backup éjecté : retour au Mac."
    pointer_vers "$LOCAL"
    echo "  Vous pouvez maintenant éjecter le disque SAVED et fermer cette fenêtre."
    ;;
  *)
    echo "  Choix invalide. Rien n'a été modifié."
    exit 1
    ;;
esac
