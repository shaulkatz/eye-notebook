'use strict';
// שחזורים. כל שחזור מלא: כל השאלות שבמקור, גם כשהן חוזרות על שאלות משחזורים אחרים.
// פריט: [מספר, עמוד|null, שאלה, אפשרויות, אינדקס נכון, הסבר, הסבר לכל אפשרות, מזהה נושא, {more, img, credit, orig, finding} אופציונלי]
const reconstructionSets = [];
function addSet(set, items) {
  reconstructionSets.push(set);
  chapters[set.id] = {sections: topics.map(([id, title]) => [id, title, []])};
  for (const [number, page, q, a, k, e, x, section, extra] of items)
    questions.push(Object.assign({id: set.id + '-' + number, topic: set.id, section, number, page, q, a, k, e, x}, extra || {}));
}
