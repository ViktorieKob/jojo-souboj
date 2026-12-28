cat a.html b1.js b2.js b3.js b5.js b4.js > index.html; echo '</script></body></html>' >> index.html
cat b1.js b2.js b3.js b5.js b4.js > /tmp/s.js; node --check /tmp/s.js && wc -c index.html
