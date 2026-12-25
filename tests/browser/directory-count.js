// The company directory lists the dataset companies, the current additions and the other research profiles.
const researchProfileCount = 36;
const directoryCount = require('../../data/canonical.json').companies.length
  + require('../../data/current-companies.json').entries.length + researchProfileCount;
module.exports = { directoryCount, researchProfileCount };
