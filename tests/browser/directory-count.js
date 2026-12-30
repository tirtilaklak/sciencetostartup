// The company directory lists the dataset companies, the current additions and the other research profiles.
// TELUS Digital is now selected in the current registry, not this remaining group.
const researchProfileCount = 35;
const directoryCount = require('../../data/canonical.json').companies.length
  + require('../../data/current-companies.json').entries.length + researchProfileCount;
module.exports = { directoryCount, researchProfileCount };
