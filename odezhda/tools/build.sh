P=/home/user/3d-bee-presentation/odezhda; cd ~/studio/web
NODE_PATH=~/studio/web/node_modules npx esbuild $P/src/app.js --bundle --format=esm --minify --target=es2022 --charset=utf8 --outfile=$P/site/app.js --log-level=warning && ls -la $P/site/app.js | awk '{print $5}'
