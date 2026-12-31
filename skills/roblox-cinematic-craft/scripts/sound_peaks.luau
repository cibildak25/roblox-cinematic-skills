-- Where does a sound begin, where is its peak, how loud is it?
-- Run on the Client in Play (PlaybackLoudness is always 0 in Edit). Silent, takes up to 22 s, looks at the first 10 s of each sound.
-- Before: workspace:SetAttribute("SoundIds", "9120115042,1843023670") on the same client.
-- Last column: ten steps of loudness over the sound, 0 to 9.
local RUN, SS = game:GetService("RunService"), game:GetService("SoundService")
local quiet = Instance.new("SoundGroup") quiet.Volume, quiet.Parent = 0, SS
local list = {}
for id in string.gmatch(workspace:GetAttribute("SoundIds") or "", "%d+") do local s = Instance.new("Sound") s.SoundId, s.Volume, s.SoundGroup, s.Parent = "rbxassetid://" .. id, 1, quiet, quiet table.insert(list, {id = id, s = s, v = {}}) end
local t0 = os.clock() while os.clock() - t0 < 12 do local all = true for _, q in list do all = all and q.s.IsLoaded end if all then break end task.wait(0.1) end
for _, q in list do q.s:Play() end
t0 = os.clock()
while os.clock() - t0 < 10 do RUN.Heartbeat:Wait() for _, q in list do if q.s.IsPlaying then local i = math.floor(q.s.TimePosition / 0.05) + 1 q.v[i] = math.max(q.v[i] or 0, q.s.PlaybackLoudness) end end end
local out = {}
for _, q in list do
	local top, at, first, n, sum = 0, 0, nil, 0, 0
	for i = 1, 200 do local x = q.v[i] if x then n += 1 sum += x if x > top then top, at = x, (i - 1) * 0.05 end end end
	for i = 1, 200 do if (q.v[i] or 0) > top * 0.2 then first = (i - 1) * 0.05 break end end
	local shape = {} local long = math.min(q.s.TimeLength, 10) for k = 0, 9 do local m = 0 for i = math.floor(k * long / 0.5) + 1, math.floor((k + 1) * long / 0.5) do m = math.max(m, q.v[i] or 0) end table.insert(shape, tostring(math.floor(9 * m / math.max(top, 1) + 0.5))) end
	table.insert(out, string.format("%s  long %.2f  starts %.2f  peak %3.0f at %.2f  mean %3.0f  %s", q.id, q.s.TimeLength, first or -1, top, at, sum / math.max(n, 1), table.concat(shape)))
end
quiet:Destroy()
return table.concat(out, "\n")
