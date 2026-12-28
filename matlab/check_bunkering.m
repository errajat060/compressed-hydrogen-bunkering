function check_bunkering()
% Compare printed cases with Python using tests/compare_matlab.py.
fprintf('MATLAB_VERSION:%s\n', version);
cases = {
    'example', 2, 20e5, 300, 280, 0.02, 350e5, 4124, 1.4;
    'zero', 2, 20e5, 300, 280, 0.02, 20e5, 4124, 1.4;
    'cooling', 2, 20e5, 300, 150, 0.02, 100e5, 4124, 1.4;
    'fast', 2, 20e5, 300, 280, 0.04, 100e5, 4124, 1.4;
    'custom', 1.2, 10e5, 320, 260, 0.01, 120e5, 4100, 1.3;
};
for i = 1:size(cases, 1)
    values = cases(i, 2:end);
    result = bunkering(values{:});
    fprintf('CASE:%s,%.17g,%.17g,%.17g,%.17g,%.17g\n', cases{i, 1}, ...
        result.time_s, result.mass_kg, result.temperature_k, ...
        result.pressure_pa, result.internal_energy_j);
end
base = {2, 20e5, 300, 280, 0.02, 350e5, 4124, 1.4};
for i = 1:numel(base)
    for bad = [0, -1, NaN, Inf]
        inputs = base;
        inputs{i} = bad;
        assert_invalid(inputs);
    end
end
inputs = base; inputs{8} = 1; assert_invalid(inputs);
inputs = base; inputs{6} = 19e5; assert_invalid(inputs);
fprintf('INVALID_INPUT_CHECKS:passed\n');
end

function assert_invalid(inputs)
try
    bunkering(inputs{:});
catch exception
    if strcmp(exception.identifier, 'bunkering:InvalidInput')
        return;
    end
    rethrow(exception);
end
error('bunkering:TestFailure', 'Invalid input was accepted.');
end
