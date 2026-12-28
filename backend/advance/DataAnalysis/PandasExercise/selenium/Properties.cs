using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System;
using System.Collections.Generic;
using System.IO;

namespace seleniumfirst
{
    public  class Properties
    {

        private readonly Dictionary<string, string> _properties = new Dictionary<string, string>();

        public void Load(string filePath)
        {
            foreach (var line in File.ReadLines(filePath))
            {
                // Skip comments and empty lines
                if (string.IsNullOrWhiteSpace(line) || line.StartsWith("#"))
                    continue;

                var keyValue = line.Split(new[] { '=' }, 2);

                if (keyValue.Length == 2)
                {
                    _properties[keyValue[0].Trim()] = keyValue[1].Trim();
                }
            }
        }

        public string GetProperty(string key)
        {
            return _properties.ContainsKey(key) ? _properties[key] : null;
        }
    }
}
