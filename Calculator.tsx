import React, { useState, useEffect } from 'react';

interface AdditionalSupportItem {
  id: string;
  name: string;
  quantity: number;
  unitCost: number;
  total: number;
}

interface ProductSoR {
  id: string;
  name: string;
  materials: number;
  tasks: number;
  labour: number;
  baseCost: number;
}

const Calculator: React.FC = () => {
  const [client, setClient] = useState('');
  const [region, setRegion] = useState('');
  const [productSoR, setProductSoR] = useState('');
  const [riskUplift, setRiskUplift] = useState(0);
  const [additionalSupportItems, setAdditionalSupportItems] = useState<AdditionalSupportItem[]>([]);
  const [showFormula, setShowFormula] = useState(false);

  // Sample data
  const regions = ['NSW', 'VIC', 'QLD', 'SA', 'WA', 'TAS', 'NT', 'ACT'];
  const products: ProductSoR[] = [
    { id: '1', name: 'Standard Demolition', materials: 500, tasks: 800, labour: 1200, baseCost: 2500 },
    { id: '2', name: 'Hazardous Material Removal', materials: 1200, tasks: 1500, labour: 2000, baseCost: 4700 },
    { id: '3', name: 'Structural Demolition', materials: 800, tasks: 2000, labour: 3000, baseCost: 5800 }
  ];

  const selectedProduct = products.find(p => p.id === productSoR);
  const baseCost = selectedProduct?.baseCost || 0;
  const additionalSupportCost = additionalSupportItems.reduce((sum, item) => sum + item.total, 0);
  const subtotal = baseCost + additionalSupportCost;
  const riskMultiplier = 1 + (riskUplift / 100);
  const total = subtotal * riskMultiplier;

  const addAdditionalSupportItem = () => {
    const newItem: AdditionalSupportItem = {
      id: Date.now().toString(),
      name: '',
      quantity: 1,
      unitCost: 0,
      total: 0
    };
    setAdditionalSupportItems([...additionalSupportItems, newItem]);
  };

  const updateAdditionalSupportItem = (id: string, field: keyof AdditionalSupportItem, value: string | number) => {
    setAdditionalSupportItems(items => 
      items.map(item => {
        if (item.id === id) {
          const updated = { ...item, [field]: value };
          if (field === 'quantity' || field === 'unitCost') {
            updated.total = updated.quantity * updated.unitCost;
          }
          return updated;
        }
        return item;
      })
    );
  };

  const removeAdditionalSupportItem = (id: string) => {
    setAdditionalSupportItems(items => items.filter(item => item.id !== id));
  };

  const getCurrentTimestamp = () => {
    const now = new Date();
    return now.toLocaleString('en-AU', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
      hour12: true
    });
  };

  return (
    <div className="rate-card-calculator">
      <div className="calculator-layout">
        {/* Left Panel - Form */}
        <div className="form-panel">
          <h2>Form - Rate Card Calculator</h2>
          
          <div className="form-group">
            <label>CLIENT:</label>
            <div className="input-with-dropdown">
              <input 
                type="text" 
                placeholder="Search or create a client..."
                value={client}
                onChange={(e) => setClient(e.target.value)}
              />
              <span className="dropdown-arrow">▼</span>
            </div>
          </div>

          <div className="form-group">
            <label>REGION:</label>
            <div className="input-with-dropdown">
              <input 
                type="text" 
                placeholder="Search or pick a region..."
                value={region}
                onChange={(e) => setRegion(e.target.value)}
                list="regions"
              />
              <datalist id="regions">
                {regions.map(region => (
                  <option key={region} value={region} />
                ))}
              </datalist>
              <span className="dropdown-arrow">▼</span>
            </div>
          </div>

          <div className="form-group">
            <label>PRODUCT / SOR:</label>
            <div className="input-with-dropdown">
              <input 
                type="text" 
                placeholder={region ? "Select a product..." : "Select a region first..."}
                value={selectedProduct?.name || productSoR}
                onChange={(e) => {
                  const selectedProduct = products.find(p => p.name === e.target.value);
                  setProductSoR(selectedProduct ? selectedProduct.id : e.target.value);
                }}
                disabled={!region}
                list="products"
              />
              <datalist id="products">
                {products.map(product => (
                  <option key={product.id} value={product.name} />
                ))}
              </datalist>
              <span className="dropdown-arrow">▼</span>
            </div>
          </div>

          <div className="form-group">
            <label>RISK UPLIFT (%):</label>
            <div className="risk-input-group">
              <input 
                type="number" 
                placeholder="e.g. 10"
                value={riskUplift}
                onChange={(e) => setRiskUplift(Number(e.target.value))}
                min="0"
              />
              <span className="multiplier-display">% Multiplier: x{riskMultiplier.toFixed(2)}</span>
            </div>
          </div>

          <div className="form-group">
            <label>ADDITIONAL SUPPORT:</label>
            <button className="add-item-btn" onClick={addAdditionalSupportItem}>
              + Add item
            </button>
            <p className="help-text">Each line: name, qty, unit cost.</p>
            
            {additionalSupportItems.map(item => (
              <div key={item.id} className="support-item">
                <input 
                  type="text" 
                  placeholder="Item name"
                  value={item.name}
                  onChange={(e) => updateAdditionalSupportItem(item.id, 'name', e.target.value)}
                />
                <input 
                  type="number" 
                  placeholder="Qty"
                  value={item.quantity}
                  onChange={(e) => updateAdditionalSupportItem(item.id, 'quantity', Number(e.target.value))}
                  min="1"
                />
                <input 
                  type="number" 
                  placeholder="Unit cost"
                  value={item.unitCost}
                  onChange={(e) => updateAdditionalSupportItem(item.id, 'unitCost', Number(e.target.value))}
                  min="0"
                  step="0.01"
                />
                <span className="item-total">${item.total.toFixed(2)}</span>
                <button 
                  className="remove-btn"
                  onClick={() => removeAdditionalSupportItem(item.id)}
                >
                  ×
                </button>
              </div>
            ))}
          </div>

          <div className="form-actions">
            <button className="btn-save">Save</button>
            <button className="btn-draft">Draft</button>
          </div>
        </div>

        {/* Right Panel - Quote Summary */}
        <div className="quote-summary-panel">
          <div className="summary-header">
            <h2>Quote Summary</h2>
            <a href="#" className="download-pdf">Download PDF</a>
          </div>

          <div className="summary-boxes">
            <div className="summary-box">
              <div className="box-label">Base</div>
              <div className="box-value">${baseCost.toFixed(2)}</div>
            </div>
            <div className="summary-box">
              <div className="box-label">Support</div>
              <div className="box-value">${additionalSupportCost.toFixed(2)}</div>
            </div>
            <div className="summary-box">
              <div className="box-label">Subtotal</div>
              <div className="box-value">${subtotal.toFixed(2)}</div>
            </div>
            <div className="summary-box total-box">
              <div className="box-label">Total</div>
              <div className="box-value">${total.toFixed(2)}</div>
            </div>
          </div>

          <div className="summary-details">
            <div className="detail-row">
              <span className="detail-label">Timestamp:</span>
              <span className="detail-value">{getCurrentTimestamp()}</span>
            </div>
            <div className="detail-row">
              <span className="detail-label">Client:</span>
              <span className="detail-value">{client || '-'}</span>
            </div>
            <div className="detail-row">
              <span className="detail-label">Region:</span>
              <span className="detail-value">{region || '-'}</span>
            </div>
            <div className="detail-row">
              <span className="detail-label">Product / SoR:</span>
              <span className="detail-value">{selectedProduct?.name || '-'}</span>
            </div>
            <div className="detail-row">
              <span className="detail-label">Risk (input):</span>
              <span className="detail-value">{riskUplift}% (x{riskMultiplier.toFixed(2)})</span>
            </div>
          </div>

          <div className="cost-breakdown">
            <h3>Base (from Product/SoR):</h3>
            <div className="breakdown-item">
              <span>Materials:</span>
              <span>{selectedProduct ? `$${selectedProduct.materials.toFixed(2)}` : 'No items'}</span>
            </div>
            <div className="breakdown-item">
              <span>Tasks:</span>
              <span>{selectedProduct ? `$${selectedProduct.tasks.toFixed(2)}` : 'No items'}</span>
            </div>
            <div className="breakdown-item">
              <span>Labour:</span>
              <span>{selectedProduct ? `$${selectedProduct.labour.toFixed(2)}` : 'No items'}</span>
            </div>
            <div className="breakdown-item">
              <span>Base cost:</span>
              <span>${baseCost.toFixed(2)}</span>
            </div>

            <h3>Additional support:</h3>
            {additionalSupportItems.length === 0 ? (
              <div className="breakdown-item">
                <span>No items</span>
              </div>
            ) : (
              additionalSupportItems.map(item => (
                <div key={item.id} className="breakdown-item">
                  <span>{item.name || 'Unnamed item'}:</span>
                  <span>${item.total.toFixed(2)}</span>
                </div>
              ))
            )}
            <div className="breakdown-item">
              <span>Additional support cost:</span>
              <span>${additionalSupportCost.toFixed(2)}</span>
            </div>

            <div className="breakdown-item">
              <span>Subtotal (before risk):</span>
              <span>${subtotal.toFixed(2)}</span>
            </div>
            <div className="breakdown-item">
              <span>Risk multiplier:</span>
              <span>x{riskMultiplier.toFixed(2)}</span>
            </div>
            <div className="breakdown-item total-breakdown">
              <span>Total:</span>
              <span>${total.toFixed(2)}</span>
            </div>
          </div>

          <div className="formula-section">
            <button 
              className="formula-toggle"
              onClick={() => setShowFormula(!showFormula)}
            >
              <span className={`arrow ${showFormula ? 'down' : 'right'}`}>▶</span>
              Show formula
            </button>
            {showFormula && (
              <div className="formula-content">
                <p>Total = (Base Cost + Additional Support) × (1 + Risk Uplift%)</p>
                <p>Total = (${baseCost.toFixed(2)} + ${additionalSupportCost.toFixed(2)}) × {riskMultiplier.toFixed(2)}</p>
                <p>Total = ${total.toFixed(2)}</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default Calculator;