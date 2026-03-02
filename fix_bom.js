const fs = require('fs');
const files = [
    'c:\\Users\\Lenovo\\Desktop\\Project PLH\\Project\\index\\index.html',
    'c:\\Users\\Lenovo\\Desktop\\Project PLH\\Project\\about\\about.html'
];
for (let file of files) {
    let content = fs.readFileSync(file, 'utf8');
    // Strip any characters before the first '<'
    if (content[0] !== '<') {
        let index = content.indexOf('<');
        if (index !== -1) {
            fs.writeFileSync(file, content.substring(index), 'utf8');
            console.log('Fixed BOM in ' + file);
        }
    }
}
