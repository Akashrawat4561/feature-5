import React, { useState, useEffect } from 'react';
import { MapContainer, TileLayer, GeoJSON, useMap } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import axios from 'axios';
import { Shield, MapPin, Wind, AlertTriangle, Navigation } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

const API_BASE = '/api/v1';

function HazardMap({ hazards, route }) {
  const map = useMap();
  
  useEffect(() => {
    if (route) {
      // Fit map to route bounds if needed
    }
  }, [route]);

  return (
    <>
      <TileLayer
        url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>'
      />
      {hazards.flood_polygons && hazards.flood_polygons.map((poly, i) => (
        <GeoJSON 
          key={`flood-${i}`} 
          data={poly} 
          style={{ color: '#3b82f6', fillColor: '#3b82f6', fillOpacity: 0.4 }} 
        />
      ))}
      {route && (
        <GeoJSON 
          data={route} 
          style={{ color: '#10b981', weight: 5, opacity: 0.8 }} 
        />
      )}
    </>
  );
}

function App() {
  const [hazards, setHazards] = useState({ flood_polygons: [], blocked_edges: [] });
  const [route, setRoute] = useState(null);
  const [loading, setLoading] = useState(false);
  const [start, setStart] = useState('37.7749, -122.4194');
  const [end, setEnd] = useState('37.8044, -122.2711');

  useEffect(() => {
    fetchHazards();
    const interval = setInterval(fetchHazards, 30000); // Refresh every 30s
    return () => clearInterval(interval);
  }, []);

  const fetchHazards = async () => {
    try {
      const res = await axios.get(`${API_BASE}/hazards`);
      setHazards(res.data);
    } catch (err) {
      console.error("Failed to fetch hazards", err);
    }
  };

  const handleRoute = async () => {
    setLoading(true);
    try {
      const startCoords = start.split(',').map(c => parseFloat(c.trim()));
      const endCoords = end.split(',').map(c => parseFloat(c.trim()));
      const res = await axios.post(`${API_BASE}/route`, {
        start: startCoords,
        end: endCoords
      });
      setRoute(res.data.route);
    } catch (err) {
      console.error("Routing failed", err);
      alert("No safe route found or server error");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <div className="map-container">
        <MapContainer center={[37.7749, -122.4194]} zoom={12} style={{ height: '100%', width: '100%' }} zoomControl={false}>
          <HazardMap hazards={hazards} route={route} />
        </MapContainer>
      </div>

      <motion.div 
        initial={{ x: -400, opacity: 0 }}
        animate={{ x: 0, opacity: 1 }}
        transition={{ type: "spring", damping: 20 }}
        className="overlay-panel glass"
      >
        <div className="header">
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
            <Shield className="text-primary" size={32} />
            <h1>SatHazard AI</h1>
          </div>
          <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>Real-time Satellite Hazard Mapping & Routing</p>
        </div>

        <div className="status-grid" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px' }}>
          <div className="glass" style={{ padding: '12px', background: 'rgba(255,255,255,0.03)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '4px' }}>
              <AlertTriangle size={16} className="text-hazard-yellow" />
              <span style={{ fontSize: '0.8rem', fontWeight: 600 }}>Active Hazards</span>
            </div>
            <span style={{ fontSize: '1.2rem', fontWeight: 700 }}>{hazards.flood_polygons.length} Areas</span>
          </div>
          <div className="glass" style={{ padding: '12px', background: 'rgba(255,255,255,0.03)' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '4px' }}>
              <Wind size={16} className="text-primary" />
              <span style={{ fontSize: '0.8rem', fontWeight: 600 }}>Weather</span>
            </div>
            <span style={{ fontSize: '1.2rem', fontWeight: 700 }}>Stable</span>
          </div>
        </div>

        <div className="routing-section" style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <div className="input-group">
            <label><MapPin size={14} inline /> Start Coordinates</label>
            <input value={start} onChange={e => setStart(e.target.value)} placeholder="Lat, Lon" />
          </div>
          <div className="input-group">
            <label><Navigation size={14} inline /> Destination Coordinates</label>
            <input value={end} onChange={e => setEnd(e.target.value)} placeholder="Lat, Lon" />
          </div>
          
          <button 
            onClick={handleRoute} 
            disabled={loading}
            className="glow-button"
            style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '10px' }}
          >
            {loading ? 'Calculating...' : 'Calculate Safe Route'}
          </button>
        </div>

        {route && (
          <motion.div 
            initial={{ height: 0, opacity: 0 }}
            animate={{ height: 'auto', opacity: 1 }}
            className="route-info glass" 
            style={{ padding: '16px', marginTop: 'auto', background: 'rgba(16, 185, 129, 0.1)' }}
          >
            <h3 style={{ fontSize: '0.9rem', color: '#10b981', marginBottom: '4px' }}>✓ Safe Route Found</h3>
            <p style={{ fontSize: '0.8rem', color: 'var(--text-muted)' }}>Path optimized to avoid detected flood zones and blocked roads.</p>
          </motion.div>
        )}
      </motion.div>
    </div>
  );
}

export default App;
