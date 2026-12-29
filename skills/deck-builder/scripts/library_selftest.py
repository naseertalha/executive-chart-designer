"""Exhibit library self-test: renders every chart family on neutral test data to out_selftest/.

Run after any change to exhibits.py:  python3 library_selftest.py
Every page must print OK (no overlaps, nothing off the page); then look at each page at full size.
The data here is test data only and never appears in a deck.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K
import exhibits as X

K.configure(deck='Library Test', colours=K.make_palette('#1D4E5F'), out='out_selftest', work=None)
SRC = 'Source  Test data for the exhibit library'
P = [0]


def _f(v):
    return f"{v:,.0f}" if v >= 1 else f"{v:.1f}"


def page(name, sub, parts):
    P[0] += 1
    h = ''.join(p[0] for p in parts)
    s = ''.join(p[1] for p in parts)
    K.add(f'{P[0]:02d}_{name}', K.page(P[0], name.replace('_', ' ').title(), sub, h, s, SRC))


segs = ['Segment A', 'Segment B', 'Segment C', 'Segment D', 'Segment E']
page('ranked_bar_and_dot_plot', 'Ranked bar on the left and dot plot on the right',
     [X.ranked_bar(list(zip(segs + ['Segment F'], [420, 310, 180, 95, 60, 30])), x=56, y=200, w=700, name_w=180, emph=('Segment A',), unit='m'),
      X.dot_plot(list(zip(segs, [8.4, 8.1, 7.9, 7.6, 7.5])), x=840, y=200, w=700, name_w=180, emph=('Segment C',), unit='%', lo=7, hi=9)])
page('clustered_column', 'Actual against budget and prior year, with the gap marked where it matters',
     [X.clustered_column(['Q1', 'Q2', 'Q3', 'Q4'], [('Actual', [120, 135, 128, 150]), ('Budget', [125, 130, 140, 145]), ('Prior year', [110, 118, 122, 131])],
                         x=80, y=230, w=1300, h=430, diff=(0, 1), unit='m')])
page('butterfly', 'Gains against losses by item on 1 scale, sorted by net',
     [X.butterfly([('Region North', 40, 95), ('Region South', 70, 60), ('Region East', 25, 80), ('Region West', 90, 30), ('Region Central', 15, 20)],
                  'Customers lost', 'Customers won', x=80, y=230, w=1400, emph=('Region West',))])
page('line_and_indexed_growth', 'Line with forecast on the left and indexed growth on the right',
     [X.line([('Revenue', [100, 112, 121, 133, 140, 152, 165], 4), ('Costs', [90, 95, 99, 108, 112, 118, 124], 4)], [2020, 2021, 2022, 2023, 2024, 2025, 2026],
             x=56, y=220, w=700, h=420, emph=('Revenue',)),
      X.indexed_growth([('Market', [50, 54, 58, 61, 66], None), ('Company', [12, 14, 17, 19, 23], None), ('Peer', [30, 31, 31, 33, 34], None)],
                       [2020, 2021, 2022, 2023, 2024], '2020', x=840, y=220, w=700, h=420, emph=('Company',))])
page('column_time_and_slope', 'Columns with a growth arrow on the left and a slope chart on the right',
     [X.column_time([2021, 2022, 2023, 2024, 2025], [210, 240, 275, 300, 342], x=56, y=210, w=680, h=440, emph=('2025',), unit='m'),
      X.slope([('Product A', 22, 31), ('Product B', 28, 24), ('Product C', 15, 17), ('Product D', 9, 21)], '2020', '2025', x=820, y=230, w=720, h=420,
              emph=('Product D',), unit='%')])
page('small_lines', 'Small multiples on identical scales, 1 panel highlighted',
     [X.small_lines([(f'Plant {c}', v) for c, v in zip('ABCDEF', [[5, 6, 7, 7, 8], [6, 6, 5, 4, 4], [3, 4, 4, 5, 5], [7, 7, 8, 9, 10], [4, 4, 4, 4, 5], [2, 3, 3, 4, 4]])],
                    [2021, 2022, 2023, 2024, 2025], x=80, y=200, w=1400, h=520, emph=('Plant B',))])
page('stacked_area', 'Layers building a growing total, labelled at the right end',
     [X.stacked_area([2021, 2022, 2023, 2024, 2025, 2026], [('Core', [100, 105, 110, 112, 115, 118]), ('Adjacent', [10, 18, 28, 40, 52, 66]), ('New', [0, 2, 6, 14, 26, 41])],
                     x=80, y=200, w=1300, h=480, emph=('New',), unit='m')])
page('stacked_column_and_100', 'Stacked columns on the left and 100% bars on the right',
     [X.stacked_column(['2023', '2024', '2025'], [('Product', [120, 130, 138]), ('Service', [60, 74, 92]), ('Licence', [20, 22, 25])], x=56, y=220, w=760, h=420, emph=('Service',)),
      X.stacked_100(['North', 'South', 'East', 'West'], [('Online', [45, 30, 52, 20]), ('Branch', [35, 50, 30, 55]), ('Partner', [20, 20, 18, 25])], x=880, y=230, w=660, name_w=110,
                    emph=('Online',))])
page('mekko', 'Market size by segment with share inside each, width to size',
     [X.mekko([('Retail', 420, [('Leader', 0.34), ('Challenger', 0.22), ('Others', 0.44)]), ('Business', 260, [('Leader', 0.18), ('Challenger', 0.40), ('Others', 0.42)]),
               ('Public', 140, [('Leader', 0.55), ('Challenger', 0.10), ('Others', 0.35)]), ('Export', 70, [('Leader', 0.20), ('Challenger', 0.30), ('Others', 0.50)])],
              x=80, y=220, w=1300, h=440, emph=('Challenger',), unit='€', min_label=0.08)])
page('waffle_and_donut', 'A count out of a whole on the left and 1 share on the right',
     [X.waffle(18, 25, x=80, y=240, cols=5, cell=44, label='sites already meet the standard', emph_label='Meets the standard', rest_label='Does not yet'),
      X.donut(0.38, 'of revenue from recurring contracts', x=900, y=260, r=130)])
page('floating_range_and_strip', 'Ranges by lever on the left and the spread of results on the right',
     [X.floating_range([('Pricing', 20, 45, False), ('Procurement', 15, 30, False), ('Network', 10, 60, True), ('Digital', 5, 18, False)], x=56, y=230, w=700, h=400,
                       emph=('Network',), unit='m', point={'Pricing': 32}),
      X.strip([('Branch A', [3, 4, 4.5, 5, 5.2, 6, 7, 9.5]), ('Branch B', [2, 2.5, 3, 3.5, 4, 4.2, 5]), ('Branch C', [4, 5, 5.5, 6, 6.5, 7, 7.2, 8])], x=820, y=260, w=720,
              name_w=140, emph=('Branch C',), outliers={'Branch A': [(9.5, 'Site 14')]})])
page('scatter_bubble_and_2x2', 'Bubble scatter with a hurdle line on the left and a measured 2x2 on the right',
     [X.scatter([('Unit A', 12, 9), ('Unit B', 25, 14), ('Unit C', 40, 7), ('Unit D', 55, 16), ('Unit E', 30, 11)], 'Invested capital, €m', 'Return, %', x=150, y=230, w=560, h=420,
                emph=('Unit C',), ref=('y', 10, 'Hurdle rate 10%'), offsets={'Unit E': (14, -34)}, sizes={'Unit A': 5, 'Unit B': 9, 'Unit C': 20, 'Unit D': 14, 'Unit E': 7}, size_label='Bubble area to headcount'),
      X.measured_2x2([('Item P', 3, 8), ('Item Q', 7, 7), ('Item R', 8, 2), ('Item S', 2, 3), ('Item T', 6, 4)], 'Market growth, %', 'Relative share, %', 5, 5,
                     ('Develop', 'Lead', 'Exit', 'Harvest'), x=930, y=230, w=560, h=420, emph=('Item R',), xr=(0, 10), yr=(0, 10))])
page('cost_curve', 'Assets above the market price sit in the accent, width to capacity',
     [X.cost_curve([('Plant 1', 40, 22), ('Plant 2', 25, 30), ('Plant 3', 60, 35), ('Plant 4', 30, 41), ('Plant 5', 45, 48), ('Plant 6', 20, 58), ('Plant 7', 35, 66)],
                   (50, 'Market price'), x=80, y=220, w=1400, h=440, unit='/t', cap_label='Capacity, kt', cost_label='Cash cost')])
page('driver_tree', 'Root on the left, values at every node, right-angle connectors',
     [X.driver_tree(('Operating profit', '€120m', [('Revenue', '€800m', [('Volume', '1.6m units', []), ('Price', '€500 per unit', [])]),
                                                   ('Costs', '€680m', [('Materials', '€410m', []), ('Labour', '€190m', []), ('Overheads', '€80m', [])])]),
                    x=80, y=200, w=1300, h=560, emph=('Price',))])
page('variance', 'Actual against budget by month, favourable and unfavourable variance below',
     [X.variance(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'], [102, 98, 110, 95, 120, 118], [100, 100, 105, 105, 110, 115], x=80, y=200, w=1300, h=500, unit='m')])
page('flow_columns_and_share_shift', 'Straight-connector flows on the left and share shift on the right',
     [X.flow_columns([('Produced', [('Domestic', 60), ('Export', 40)]), ('Shipped', [('Domestic', 55), ('Export', 37), ('Lost', 8)])], x=220, y=240, w=480, h=420, bw=90, emph=('Lost',)),
      X.share_shift([('Products', [('Top 10', 20), ('Rest', 80)]), ('Revenue', [('Top 10', 55), ('Rest', 45)]), ('Profit', [('Top 10', 78), ('Rest', 22)])],
                    x=860, y=240, w=440, h=420, bw=100, emph=('Top 10',))])
tiles = [(f'{chr(65 + r)}{c + 1}', r, c, (r * 7 + c * 3) % 23, (r, c) in ((1, 4), (3, 2))) for r in range(6) for c in range(9)]
page('tile_map', 'Equal tiles shaded low to high, priority tiles in the accent',
     [X.tile_map(tiles, x=80, y=220, tile=56)])
page('gantt', 'Activities on 1 time axis with milestones in their own row',
     [X.gantt([('Design', 2026.0, 2026.4), ('Build', 2026.3, 2027.2), ('Test', 2027.0, 2027.5), ('Roll out', 2027.4, 2028.3)], 2026, 2028.5,
              milestones=[('Board approval', 2026.05), ('Go live', 2027.5), ('Full benefits', 2028.3)], x=80, y=240, w=1400, row_h=56, emph=('Build',),
              ticks=[(2026, '2026'), (2027, '2027'), (2028, '2028')])])
page('value_build', 'Value building by wave above, the plan beneath on the same axis',
     [X.value_build([2026, 2027, 2028, 2029], [('Wave 1', [5, 20, 30, 32]), ('Wave 2', [0, 5, 18, 30]), ('Wave 3', [0, 0, 4, 15])],
                    [('Wave 1', 2026, 2027.5), ('Wave 2', 2026.8, 2028.5), ('Wave 3', 2027.6, 2029)], 2026, 2029, x=80, y=190, w=1200, h=600, unit='m', emph=('Wave 3',))])
page('capability_matrix', 'Today against target on a defined scale, the largest gaps in the accent',
     [X.capability_matrix([('Pricing analytics', 1, 4), ('Demand planning', 2, 3), ('Supplier management', 3, 3), ('Customer data', 0, 3), ('Cost control', 3, 4)],
                          x=80, y=230)])
page('from_to', 'What changes from the old model to the new',
     [X.from_to([('Pricing', 'List price with ad hoc discounts', 'Value-based price bands', 'Margin up 2 points in pilots', 'tag'),
                 ('Planning', 'Annual budget', 'Rolling 18-month forecast', 'Variance halved in 2 units', 'calendar-stats'),
                 ('Capital', 'Spread across all units', 'Concentrated on 3 growth units', 'Return gap of 6 points', 'coins'),
                 ('Reporting', 'Monthly pack of 60 pages', 'Weekly 1-page dashboard', 'Board asked for it in 2025', 'report-analytics')], x=80, y=230)])
page('micro_exhibits_and_fill_gauge', 'Headline numbers with tiny exhibits on the left and fill gauges on the right',
     [X.micro_exhibits([('62%', 'of revenue from the top 3 products', 'share', 0.62), ('€40m', 'gap between plan and forecast', 'gap', (180, 140)),
                        ('7.4%', 'return, inside a 6% to 9% range', 'range', (6, 9, 7.4)), ('81%', 'of demand met from own supply', 'gauge', 0.81)], x=56, y=200, w=640),
      X.fill_gauge([('North', 0.92), ('South', 0.61), ('East', 0.38), ('West', 0.74)], kind='vial', x=760, y=230, w=780, h=360, emph=('East',))])
page('arrow_plot', 'Movement of each group on an index whose zones carry meaning',
     [X.arrow_plot([('Group 1', -0.12, 0.05), ('Group 2', 0.08, 0.22), ('Group 3', 0.15, 0.02), ('Group 4', -0.25, -0.18)],
                   [(-0.4, -0.05, 'Favours the poorest'), (-0.05, 0.05, 'Even'), (0.05, 0.4, 'Favours the richest')], -0.4, 0.4,
                   x=80, y=290, w=1300, emph=('Group 3',), fmt=lambda v: f"{v:+.2f}".replace('-', '\u2212'))])
page('zoom_bars_and_nested_circles', 'A slice magnified on the left and nested circles on the right',
     [X.zoom_bars(('Total spend', 1000), [('Staff', 520), ('Property', 240), ('Technology', 90), ('Other', 150)], ('Technology', [('Cloud', 40), ('Licences', 30), ('Devices', 20)]),
                  x=80, y=230, w=760, h=420, unit='m'),
      X.nested_circles([('2015', 120), ('2020', 410), ('2025', 1300)], x=920, y=240, h=400, emph=('2025',), unit='m')])
page('pareto_and_log_ladder', 'Pareto with a running total on the left and a log ladder on the right',
     [X.pareto([(f'C{i}', v) for i, v in enumerate([340, 220, 130, 90, 60, 50, 40, 30, 25, 15], 1)], x=56, y=220, w=760, h=420),
      X.log_ladder([('Pilot', 0.4), ('Plant', 12), ('Programme', 180), ('Sector', 2400), ('Economy', 41000)], x=900, y=200, w=640, h=460, emph=('Programme',), unit='€', fmt=lambda v: _f(v))])
page('projection_band', 'Actual layers extended by a hatched projection',
     [X.projection_band([2021, 2022, 2023, 2024, 2025, 2026, 2027], [('Base', [50, 52, 54, 55, 57, 58, 60]), ('Growth', [5, 8, 12, 15, 20, 26, 33])], 4,
                        x=80, y=220, w=1300, h=440, unit='m', growth='Growth layer 22% a year in the projection')])
page('link_diagram_and_evidence_shelf', 'Coverage of problems on the left and evidence grades on the right',
     [X.link_diagram(['Late deliveries', 'High returns', 'Stock-outs', 'Slow claims'], ['New carrier', 'Quality gate', 'Safety stock'], [(0, 0), (2, 0), (2, 2), (1, 1)],
                     x=60, y=260, w=760),
      X.evidence_shelf([(f'R{i}', g) for i, g in enumerate(['Supports'] * 9 + ['Partly'] * 6 + ['Weak'] * 4 + ['Not verified'] * 3)],
                       ['Supports', 'Partly', 'Weak', 'Not verified'], x=900, y=280, w=620, h=260)])
page('unit_map_and_iso_share', 'Every item by status on the left and share rays on the right',
     [X.unit_map(['Done'] * 41 + ['In progress'] * 22 + ['Not started'] * 13, [('Done', K.A), ('In progress', K.G2), ('Not started', K.G4)], x=60, y=220, cell=40),
      X.iso_share_rays([('2021', 400, 48), ('2023', 520, 57), ('2025', 700, 63)], [0.08, 0.10, 0.12], 'Market, €m', 'Company sales, €m', x=980, y=220, w=520, h=440,
                       emph=('2025',))])
page('decision_path', 'Questions in order, each yes exiting to an option with its drawback',
     [X.decision_path([('Is speed the deciding factor', 'Buy', 'Higher price and less control'), ('Is the capability core to the strategy', 'Build', 'Slower, needs scarce skills'),
                       ('Can a partner share the risk', 'Partner', 'Shared upside and governance effort')], ('Defer', 'No clear fit yet, review in 6 months'), x=80, y=330)])
page('trade_off', 'Each option buys advantages at a stated cost, the deciding drawback in the accent',
     [X.trade_off([('Build', ['Full control', 'Fits the strategy'], ['Slowest', 'Needs scarce skills']), ('Buy', ['Fastest', 'Proven product', 'Ready team'], ['Highest price', 'Integration risk']),
                   ('Partner', ['Shared risk'], ['Shared upside', 'Governance effort', 'Exit is hard'])], x=120, y=200, w=1300, h=500, decide=('Highest price',))])
page('positioning_and_fit_zones', 'Options positioned on stated dimensions on the left and fit zones on the right',
     [X.positioning([('Option A', 1, 4), ('Option B', 3, 3), ('Option C', 5, 1), ('Option D', 4, 5)], ('Control', 'Low', 'High'), ('Speed', 'Slow', 'Fast'),
                    x=220, y=230, w=480, h=420, emph=('Option D',), rule='Positions follow the source text, scored 1 to 5'),
      X.fit_zones([('Centralise', 0, 2.5, 2.5, 5, 'rb', 'When scale matters'), ('Federate', 2.6, 5, 0, 2.8, 'lt', 'When markets differ')], ('Market diversity', 'Low', 'High'),
                  ('Scale benefit', 'Low', 'High'), x=1060, y=230, w=480, h=400)])
page('mark_matrix', 'Which factors favour which option, blank where the source is silent',
     [X.mark_matrix(['Build', 'Buy', 'Partner'], ['Speed to market', 'Control of the roadmap', 'Upfront cost', 'Skills available', 'Exit flexibility'],
                    {('Build', 'Speed to market'): 'empty', ('Buy', 'Speed to market'): 'full', ('Partner', 'Speed to market'): 'half',
                     ('Build', 'Control of the roadmap'): 'full', ('Buy', 'Control of the roadmap'): 'half', ('Build', 'Upfront cost'): 'half',
                     ('Buy', 'Upfront cost'): 'empty', ('Partner', 'Upfront cost'): 'full', ('Buy', 'Skills available'): 'full', ('Partner', 'Exit flexibility'): 'empty'},
                    x=80, y=240)])
page('factor_wheels', 'Gains and costs by factor for each option, silent segments left empty',
     [X.factor_wheels([('Build', ['gain', 'cost', 'gain', None, 'cost', 'gain']), ('Buy', ['cost', 'gain', 'gain', 'gain', None, 'cost']),
                       ('Partner', [None, 'gain', 'cost', 'gain', 'gain', None])],
                      ['Speed', 'Cost', 'Control', 'Skills', 'Risk', 'Fit'], x=200, y=220, w=1300, r=110)])

page('profile_matrix', 'Every risk of the business on 1 page, read across money at stake, status, trend and response',
     [X.profile_matrix([('Operations', [('Supply of power', {'Money at stake, bn': 2.4, 'Status': 'full', 'Trend': 'up', 'Response': 'Long-term supply contracts'}),
                                         ('Site outages', {'Status': 'half', 'Trend': 'flat', 'Response': 'Redundant design'})]),
                        ('Growth', [('Construction delays', {'Money at stake, bn': 3.1, 'Status': 'full', 'Trend': 'up', 'Response': 'Phased openings'}),
                                    ('Demand shortfall', {'Money at stake, bn': 1.2, 'Status': 'empty', 'Trend': 'flat'})]),
                        ('Finance', [('Refinancing cost', {'Money at stake, bn': 1.8, 'Status': 'empty', 'Trend': 'down', 'Response': 'Laddered maturities'}),
                                     ('Currency', {'Money at stake, bn': 0.1, 'Status': 'empty', 'Trend': 'flat', 'Response': 'Natural hedge'})])],
                       [dict(name='Money at stake, bn', kind='bar', w=380), dict(name='Status', kind='mark', w=170), dict(name='Trend', kind='trend', w=150),
                        dict(name='Response', kind='text', w=380)], x=80, y=250, emph=('Supply of power', 'Construction delays'))])
page('exposure_map', 'Each risk placed by money at stake and share of sites touched, past events grey for scale',
     [X.exposure_map([('Power supply', 2.4, 60, 2.4, 'now'), ('Construction delays', 3.1, 35, 3.1, 'now'), ('Demand shortfall', 1.2, 20, 1.2, 'possible'),
                      ('Refinancing cost', 1.8, 100, 1.8, 'possible'), ('Event A, 2021', 0.6, 15, 0.6, 'bench'), ('Event B, 2023', 1.0, 45, 1.0, 'bench')],
                     'Money at stake, bn', 'Share of sites touched, %', xsplit=1.5, ysplit=50,
                     names=('Wide but small', 'Wide and large', 'Contained', 'Concentrated and large'), x=160, y=230, w=1000, h=480,
                     size_label='Bubble area to money at stake', emph=('Power supply', 'Construction delays'))])
page('spectrum_grid', 'The range of outcomes on 1 axis, the same 4 questions answered for each case',
     [X.spectrum_grid(('Plan holds', 'Plan breaks'), ['Base case', 'Delayed openings', 'Funding squeeze'],
                      ['What moves it', 'Signal to watch', 'Effect on the plan', 'Response'],
                      {('Base case', 'What moves it'): 'Openings on schedule', ('Delayed openings', 'What moves it'): 'Permits and power arrive 2 quarters late',
                       ('Funding squeeze', 'What moves it'): 'Delays coincide with higher refinancing costs',
                       ('Base case', 'Signal to watch'): 'Quarterly openings against plan', ('Delayed openings', 'Signal to watch'): 'Permit approvals per quarter',
                       ('Funding squeeze', 'Signal to watch'): 'Spread on new issues',
                       ('Base case', 'Effect on the plan'): 'None', ('Delayed openings', 'Effect on the plan'): 'Revenue moves 6 months later',
                       ('Funding squeeze', 'Effect on the plan'): 'Spending slowed to protect the rating',
                       ('Delayed openings', 'Response'): 'Phase capital by site readiness', ('Funding squeeze', 'Response'): 'Draw the facility and defer later phases'},
                      x=80, y=230, emph=('Delayed openings',))])


page('risk_matrix', '2 of the 6 risks are both likely and costly',
     [X.risk_matrix([('Customer demand', 5, 5, 'Commercial', 'Orders arrive more slowly than the plan assumes'),
                     ('Planning consent', 4, 4, 'External', 'Sites open late because approvals come from outside'),
                     ('Supplier capacity', 4, 3, 'Delivery', 'Key suppliers cannot meet the volumes needed'),
                     ('Skills', 4, 3, 'Delivery', 'Specialist posts stay open and slow the programme'),
                     ('Input prices', 2, 2, 'Commercial', 'Costs rise faster than the budget allows'),
                     ('Trade barriers', 1, 2, 'External', 'New rules restrict access to 1 market')],
                    {'Commercial': '#1F4E79', 'External': '#B8792A', 'Delivery': '#5B8C6E'}, emph=('Customer demand', 'Planning consent'))])

stages = [('Grow', 'plant-2', 'Beans', 'Picked and dried on the farm'), ('Trade', 'ship', 'Sacks', 'Graded, stored and shipped'),
          ('Roast', 'flame', 'Roasted beans', 'Heat gives the taste'), ('Pack', 'package', 'Bags', 'Sealed to keep the taste'), ('Serve', 'mug', 'A cup', 'Sold in shops and cafes')]
page('flow_chain', 'The roaster decides the taste, and everyone after it sells that decision',
     [X.flow_chain(stages, zones=[('Farm', 0, 1), ('Plant', 2, 3), ('Shop', 4, 4)], focus=2,
                   rows=[('How each player is paid', [('Farmers', 'The price of the bean'), ('Traders', 'A margin on each sack'), ('Roasters', 'A brand price'), None, ('Cafes', 'The price of a cup')])],
                   back=(4, 2, [(3, 'Collect', 'truck', 'Used pods and packs')]))])
names = ['Search', 'Compare', 'Choose', 'Pay', 'Wait', 'Receive', 'Set up', 'First use', 'Ask for help', 'Buy again']
sc = [7.8, 6.9, 7.4, 5.1, None, 8.2, 4.6, 7.9, 5.9, 7.2]
page('journey_map', 'Paying and setting up are the 2 steps at which customers are lost',
     [X.journey_map(dict(customer=dict(who='First-time buyer', goal='a working product at home in 1 week', share='41% of orders', value='$86 an order'), scale=('Score out of 10', 0, 10), average=6.8,
        steps=[dict(name=n, stage=g, phase=p, channel=c, score=v, grade='survey', loss=l) for n, g, p, c, v, l in zip(names, ['Look'] * 3 + ['Buy'] * 3 + ['Use'] * 3 + ['Return'],
               ['Before'] * 3 + ['During'] * 5 + ['After'] * 2, ['Web', 'Web', 'Shop', 'Web', 'E-mail', 'Courier', 'At home', 'At home', 'Phone', 'Web'], sc, ['', '', '', '22% leave', '', '', '9% send back', '', '', ''])],
        moments=[dict(step='Pay', icon='credit-card', quote='The page asked for the card 2 times', quote_source='Review, May 2026', cause='2 systems ask for the same data'),
                 dict(step='Set up', icon='tool', quote='The leaflet is for another model', quote_source='Review, June 2026', cause='1 leaflet serves 3 models')]))])
page('ideas_against_tests', '2 of 4 ideas pass all 3 tests',
     [X.ideas_against_tests([('truck', 'Own delivery', 3, ['Pays in 2 years', 'Staff in place', 'Demand proven'], 'Do now'), ('building-store', 'More shops', 3, ['Pays in 4 years', 'Sites found', 'Demand proven'], 'Do next'),
                             ('world', 'Sell abroad', 1, 'No licence before 2028', 'Wait'), ('robot', 'New machine', 0, 'Costs more than it saves', 'Stop')], ['Pays back', 'Can be done', 'Customers want it'], row_h=120)])
page('cycle', 'Each new user makes the service better for the next user',
     [X.cycle([('More users', 'users', 'Each user adds requests'), ('More data', 'database', 'Requests show what works'), ('Better service', 'star', 'Results improve each week'), ('More trust', 'heart-handshake', 'Users tell others')], 'The growth cycle', focus=2)])
page('concept_curve', 'The gain of a skill rises late, long after its cost',
     [X.concept_curve([('Gain', [(0, .03), (.3, .06), (.6, .35), (1, .92)], 'a'), ('Cost', [(0, .75), (.3, .5), (.6, .33), (1, .2)], 'g')], 'Time spent on practice', 'Level', marks=[(.59, .338, 'The gain passes the cost', 26, -10)], ends=('Start', 'Years later'))])
page('network', 'The timetable touches more decisions than any other',
     [X.network({'Timetable': (800, 470), 'Crew': (520, 300), 'Fleet': (1080, 310), 'Prices': (1120, 600), 'Stations': (500, 620), 'Repairs': (800, 200), 'Energy': (800, 740)},
                [('Timetable', 'Crew'), ('Timetable', 'Fleet'), ('Timetable', 'Prices'), ('Timetable', 'Stations'), ('Timetable', 'Repairs'), ('Fleet', 'Repairs'), ('Fleet', 'Energy'), ('Crew', 'Stations')], 'Timetable')])
page('drawn_icons_and_legend', 'Icons drawn in the kit, and every mark of the legend',
     [('', ''.join(X.icon(n, 80 + i * 130, 200, 80) for i, n in enumerate(('grinding-mill', 'ladle', 'metal-coil', 'home-euro', 'jet-engine')))),
      K.legend([(m, c, {'half': 'in part'}.get(m, m.replace(':', ' '))) for m, c in (('sq', K.A), ('dot', K.P), ('ring', K.A), ('half', K.A), ('diamond', K.A), ('ringdiamond', K.A), ('triangle', K.A), ('bubble', K.A), ('tint', K.A), ('line', K.A), ('dash', K.A),
                ('arrow', K.A), ('hatch', K.A), ('hatchg', K.G2), ('hatchp', K.P), ('icon:truck', K.A))], 60, 400, gap=14)])
_ph, _ps, _pc = X.process_map([('tool', 'Repair', 'Workshop', [('Handed in', 'plain'), ('Fault described', 'problem'), ('Price worked out', 'problem'), ('Repair done', 'plain')]),
    ('receipt', 'Accounts', 'Office', [('Receipts sorted', 'problem'), ('Totals entered', 'plain'), ('Month closed', 'plain'), ('Report sent', 'plain')])])
assert _pc == {'plain': 5, 'problem': 3}
page('process_map', '3 of the 8 steps are slow, and both teams have at least 1 of them', [(_ph, _ps), K.legend([('sq', K.G4, 'Works well'), ('sq', K.P, 'Slow or often repeated')], 56, 780)])
if os.path.exists(os.path.join(K.HOME, 'maps', 'countries-10m.json')):
    page('place_map', '2 of 3 places stand on the west coast', [X.place_map(X.rings('372'), {'Dublin': (-6.26, 53.35), 'Galway': (-9.05, 53.27), 'Cork': (-8.47, 51.9)}, [('Dublin', 'Galway')], hub='Dublin', label_side={'Galway': 'left'}, box=(560, 160, 620, 640))])


def area_check():
    """A figure 4 times as large has exactly 4 times the area, in every chart with bubbles."""
    import re
    out = []
    for name, (h, s) in {'scatter': X.scatter([('a', 1, 1), ('b', 5, 5)], 'x', 'y', sizes={'a': 25, 'b': 100}),
                         'bubble_matrix': X.bubble_matrix([('a', .1, .1, 25), ('b', .5, .5, 100)], 'x', 'y'),
                         'exposure_map': X.exposure_map([('a', 1, 1, 25, 'now'), ('b', 5, 5, 100, 'now')], 'x', 'y')}.items():
        q = sorted((float(v) for v in re.findall(r"r='([\d.]+)' fill='#", s)), reverse=True)
        big = q[0]
        if not any(abs((big / v) ** 2 - 4) < .02 for v in q[1:]):
            out.append(f'{name}: areas are not exact {q[:4]}')
    return out


if __name__ == '__main__':
    if len(sys.argv) > 1:                                          # 1/3, 2/3, 3/3 run at the same time finish in a third of the time
        k, n = map(int, sys.argv[1].split('/'))
        K.OUT += f'_{k}'
        os.makedirs(K.OUT, exist_ok=True)
        K._JOBS[:] = K._JOBS[k - 1::n]
    print('\n'.join(area_check()) or 'bubble areas exact')
    res = {k: [i for i in v if i[0] != 'empty area over a quarter of the content'] for k, v in K.run(verbose=False).items()}   # test data is small
    print('\n'.join(f'{k} {v}' for k, v in res.items() if v))
    bad = {k: v for k, v in res.items() if v}
    print('ALL OK' if not bad else f'{len(bad)} pages with issues')
