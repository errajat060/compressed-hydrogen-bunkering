"""Reading page of this model. Run: python reading_page.py"""
from bunkering import Fill
from page import bars, build, line


def end(p0=20, tin=280):
    f = Fill(2.0, p0*1e5, 300.0, tin, 0.02); return f.state_at(f.time_to_pressure(350e5))


def study():
    f = Fill(2.0, 20e5, 300.0, 280.0, 0.02); stop = f.time_to_pressure(350e5)
    st = [f.state_at(stop*k/80) for k in range(81)]; last = st[-1]; m = [s.time_s/60 for s in st]
    half = f.state_at(f.time_to_pressure(100e5)); share = (half.temperature_k - 300)/(last.temperature_k - 300)
    starts = [5, 20, 50, 100, 200]; tin, p0 = list(range(230, 311, 10)), [5, 10, 20, 35, 50, 75, 100, 150, 200]
    e = [[end(p, t) for p in p0] for t in tin]
    return dict(repo='compressed-hydrogen-bunkering', thanks='Thank you to the author. I took only the topic from this thesis. The model, the numbers and the text here are my own.',
      refs=[('R. S. Rademaker', 'Assessing the thermodynamic behavior of bunkering compressed hydrogen for inland cargo vessels', 'Master&#39;s thesis, TU Delft, 2024', 'https://repository.tudelft.nl/record/uuid:b6f994c2-0d0a-4495-a69e-6642d03059cb')],
      title='Why does a hydrogen vessel get hot when you fill it?',
      lead='If you have ever pumped up a bicycle tyre, you know the pump gets warm. A hydrogen vessel does the same when it is filled. I follow one vessel here from 20 to 350 bar.',
      guess=('the hydrogen flows in at 280 K, colder than the 300 K in the vessel. Does the vessel cool down?', f'No. In this model it warms to {last.temperature_k:.0f} K, about {last.temperature_k-273.15:.0f} °C, because no heat can leave the vessel.'),
      chapters=[dict(h=f'The gas warms from 300 to {last.temperature_k:.0f} K', t=f'At 100 bar, {100*share:.0f} % of the temperature rise has already happened. After that there is so much gas in the vessel that a bit more hardly changes the temperature.', x='Pressure in the vessel, bar', y='Temperature, K', xr=[0, 360], yr=[290, 400], traces=[line('Hydrogen in the vessel', [s.pressure_pa/1e5 for s in st], [s.temperature_k for s in st])]),
                dict(h=f'Filling takes {stop/60:.0f} minutes', t=f'At a constant 0.02 kg/s the mass grows from {st[0].mass_kg:.1f} to {last.mass_kg:.1f} kg. With a faster flow it would be done sooner, but just as hot, because my model loses no heat.', x='Minutes after the start', y='Hydrogen in the vessel, kg', xr=[0, 35], yr=[0, 50], traces=[line('Hydrogen', m, [s.mass_kg for s in st])]),
                dict(h='An emptier vessel gets hotter', t='I filled each vessel to 350 bar from a different starting pressure. For an almost empty vessel the end temperature comes close to 1.4 times the inlet temperature, here 392 K.', x='Pressure at the start, bar', y='Temperature at 350 bar, K', yr=[0, 460], bar=1, dec=0, traces=[bars('End temperature', [f'{p} bar' for p in starts], [end(p).temperature_k for p in starts])])],
      tool=dict(t='Change the temperature of the incoming gas and the pressure at the start. The vessel always starts at 300 K and ends at 350 bar.', x='Inlet temperature, K', y='End temperature, K', yr=[290, 440], xr=[227, 313], s=[dict(name='Inlet temperature', unit='K', v=tin, start=5), dict(name='Pressure at the start', unit='bar', v=p0, start=2)],
                val=[[round(s.temperature_k, 3) for s in r] for r in e], text=[[f'{s.temperature_k:.0f} K ({s.temperature_k-273.15:.0f} °C) with {s.mass_kg:.1f} kg in the vessel' for s in r] for r in e]),
      inputs=[('Vessel volume', '2 m³', 'own assumption'), ('Start', '20 bar absolute, 300 K', 'own assumption'), ('Incoming hydrogen', '280 K, 0.02 kg/s', 'own assumption'), ('Gas constant of hydrogen', '4124 J/(kg K)', 'rounded textbook value'), ('Heat capacity ratio', '1.4', 'rounded textbook value')],
      limits='Hydrogen is treated as an ideal gas, which is clearly wrong at 350 bar. No heat reaches the wall, so a real vessel would warm less. There is no control or safety system.')


if __name__ == '__main__':
    build(study())
