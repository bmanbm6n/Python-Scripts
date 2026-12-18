-- Ajoute l'indicatif +223 aux numéros maliens (8 chiffres) dans l'app Contacts
-- 1) Lance d'abord avec modeTest = true : rien n'est modifié, tu vois un aperçu.
-- 2) Si l'aperçu est bon, mets modeTest à false et relance pour appliquer.

property modeTest : true

set compteur to 0
set exemples to {}

tell application "Contacts"
	set tousLesContacts to every person
	repeat with p in tousLesContacts
		set nomContact to name of p
		repeat with tel in (phones of p)
			set original to value of tel
			set nouveau to my normaliser(original)
			if nouveau is not "" and nouveau is not original then
				set compteur to compteur + 1
				if (count of exemples) < 15 then
					set end of exemples to nomContact & " : " & original & "  →  " & nouveau
				end if
				if not modeTest then set value of tel to nouveau
			end if
		end repeat
	end repeat
	if (not modeTest) and compteur > 0 then save
end tell

set AppleScript's text item delimiters to return
set apercu to exemples as text
set AppleScript's text item delimiters to ""

if modeTest then
	display dialog "APERÇU (rien n'a été modifié)" & return & return & compteur & " numéro(s) à corriger." & return & return & apercu buttons {"OK"} default button 1
else
	display dialog "Terminé : " & compteur & " numéro(s) corrigé(s)." buttons {"OK"} default button 1
end if

-- Renvoie le numéro au format "+223 XX XX XX XX", ou "" s'il ne faut pas y toucher
on normaliser(numero)
	-- Déjà au format international : on ne touche pas
	if numero starts with "+" then return ""
	set chiffres to ""
	repeat with c in (characters of numero)
		set c to c as text
		if "0123456789" contains c then set chiffres to chiffres & c
	end repeat
	if (length of chiffres) is 13 and chiffres starts with "00223" then
		set chiffres to text 6 thru -1 of chiffres
	else if (length of chiffres) is 11 and chiffres starts with "223" then
		set chiffres to text 4 thru -1 of chiffres
	else if (length of chiffres) is not 8 then
		return "" -- numéro court, étranger ou inconnu : on laisse tel quel
	end if
	return "+223 " & (text 1 thru 2 of chiffres) & " " & (text 3 thru 4 of chiffres) & " " & (text 5 thru 6 of chiffres) & " " & (text 7 thru 8 of chiffres)
end normaliser
