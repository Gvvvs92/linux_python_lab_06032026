#!bin/bash 

echo “script initializing…”

read -p "select an option " choice

if [ "$choice" = "1" ]; then 

	echo “Now running script1”
	python3 py1/word_comparison.py

elif [ "$choice" = "2" ]; then 
	echo “Now running script2”
	python3 py2/capitol_gains_tax.py

elif [ "$choice" = "3" ]; then 
	echo “Now running script3”
	python3 py3/donation.py

else 
	echo “Invalid selection”
fi