set -euo pipefail
git switch -qc add-success-color
printf 'SUCCESS = "#118844"\n' > success.py
git add success.py
git commit -qm "Add a success color"
git push -q -u origin add-success-color
git clone -q "$RUN/origin.git" "$RUN/teammate"
cd "$RUN/teammate"
sed -i.bak 's/cc2222/bb1111/' colors.py && rm colors.py.bak
git commit -qam "Darken the danger color"
git push -q origin main
