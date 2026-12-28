function result = bunkering(volume_m3, initial_pressure_pa, initial_temperature_k, ...
    inlet_temperature_k, mass_flow_kg_s, target_pressure_pa, ...
    gas_constant_j_kg_k, heat_capacity_ratio)
% Educational ideal-gas model; not for safety, operations, design, or sizing.

inputs = {volume_m3, initial_pressure_pa, initial_temperature_k, ...
    inlet_temperature_k, mass_flow_kg_s, target_pressure_pa, ...
    gas_constant_j_kg_k, heat_capacity_ratio};
for i = 1:numel(inputs)
    x = inputs{i};
    if ~isnumeric(x) || ~isreal(x) || ~isscalar(x) || isnan(x) || isinf(x) || x <= 0
        error('bunkering:InvalidInput', 'Inputs must be positive finite scalars.');
    end
end
if heat_capacity_ratio <= 1 || target_pressure_pa < initial_pressure_pa
    error('bunkering:InvalidInput', ...
        'Heat-capacity ratio must exceed one and target pressure cannot decrease.');
end

initial_mass = initial_pressure_pa * volume_m3 / ...
    (gas_constant_j_kg_k * initial_temperature_k);
pressure_rate = mass_flow_kg_s * heat_capacity_ratio * ...
    gas_constant_j_kg_k * inlet_temperature_k / volume_m3;
time_s = (target_pressure_pa - initial_pressure_pa) / pressure_rate;
mass_kg = initial_mass + mass_flow_kg_s * time_s;
temperature_k = (initial_mass * initial_temperature_k + ...
    mass_flow_kg_s * time_s * heat_capacity_ratio * inlet_temperature_k) / mass_kg;
pressure_pa = mass_kg * gas_constant_j_kg_k * temperature_k / volume_m3;
internal_energy_j = mass_kg * gas_constant_j_kg_k / ...
    (heat_capacity_ratio - 1) * temperature_k;
outputs = [time_s, mass_kg, temperature_k, pressure_pa, internal_energy_j];
if any(isnan(outputs) | isinf(outputs))
    error('bunkering:Range', 'Calculation exceeds floating-point range.');
end
result = struct('time_s', time_s, 'mass_kg', mass_kg, ...
    'temperature_k', temperature_k, 'pressure_pa', pressure_pa, ...
    'internal_energy_j', internal_energy_j);
end
